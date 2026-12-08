import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

from redis.exceptions import RedisError
from starlette.requests import Request
from starlette.responses import Response

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rate_limiter import RedisRateLimitMiddleware  # type: ignore[import-not-found]


class FakeRedis:
    def __init__(self, count: int = 1, error: RedisError | None = None) -> None:
        self.count = count
        self.error = error
        self.eval_args = None

    async def eval(self, *args):
        self.eval_args = args
        if self.error:
            raise self.error
        return self.count


def make_request(redis_client: FakeRedis, method: str = "GET") -> Request:
    return Request(
        {
            "type": "http",
            "method": method,
            "path": "/",
            "headers": [],
            "query_string": b"",
            "server": ("testserver", 80),
            "client": ("192.0.2.10", 12345),
            "scheme": "http",
            "http_version": "1.1",
            "app": SimpleNamespace(state=SimpleNamespace(redis=redis_client)),
        }
    )


class RedisRateLimitMiddlewareTests(unittest.IsolatedAsyncioTestCase):
    async def test_adds_limit_headers_to_allowed_response(self) -> None:
        redis_client = FakeRedis(count=1)
        middleware = RedisRateLimitMiddleware(lambda *_: None, limit=2, window_seconds=60)

        response = await middleware.dispatch(
            make_request(redis_client),
            lambda _: self._response(),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["X-RateLimit-Limit"], "2")
        self.assertEqual(response.headers["X-RateLimit-Remaining"], "1")
        self.assertEqual(redis_client.eval_args[1], 1)

    async def test_returns_429_after_limit_is_exceeded(self) -> None:
        redis_client = FakeRedis(count=3)
        middleware = RedisRateLimitMiddleware(lambda *_: None, limit=2, window_seconds=60)

        response = await middleware.dispatch(
            make_request(redis_client),
            lambda _: self._response(),
        )

        self.assertEqual(response.status_code, 429)
        self.assertIn("Retry-After", response.headers)

    async def test_fails_closed_when_redis_is_unavailable(self) -> None:
        redis_client = FakeRedis(error=RedisError("unavailable"))
        middleware = RedisRateLimitMiddleware(lambda *_: None, limit=2, window_seconds=60)

        with self.assertLogs("rate_limiter", level="ERROR"):
            response = await middleware.dispatch(
                make_request(redis_client),
                lambda _: self._response(),
            )

        self.assertEqual(response.status_code, 503)
        self.assertEqual(
            json.loads(response.body),
            {"detail": "Rate limiting service unavailable"},
        )

    @staticmethod
    async def _response() -> Response:
        return Response("ok")


if __name__ == "__main__":
    unittest.main()

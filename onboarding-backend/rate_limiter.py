import hashlib
import logging
import time
from collections.abc import Callable

from redis.exceptions import RedisError
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import JSONResponse, Response

logger = logging.getLogger(__name__)

_INCREMENT_SCRIPT = """
local count = redis.call("INCR", KEYS[1])
if count == 1 then
    redis.call("EXPIRE", KEYS[1], ARGV[1])
end
return count
"""


class RedisRateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(
        self,
        app: Callable,
        limit: int,
        window_seconds: int,
    ) -> None:
        super().__init__(app)
        if limit <= 0 or window_seconds <= 0:
            raise ValueError("Rate-limit requests and window must be positive integers")
        self.limit = limit
        self.window_seconds = window_seconds

    async def dispatch(
        self,
        request: Request,
        call_next: RequestResponseEndpoint,
    ) -> Response:
        if request.method == "OPTIONS":
            return await call_next(request)

        client_ip = request.client.host if request.client else "unknown"
        client_key = hashlib.sha256(client_ip.encode("utf-8")).hexdigest()
        current_window = int(time.time()) // self.window_seconds
        redis_key = f"rate-limit:{client_key}:{current_window}"

        try:
            count = int(
                await request.app.state.redis.eval(
                    _INCREMENT_SCRIPT,
                    1,
                    redis_key,
                    self.window_seconds,
                )
            )
        except RedisError:
            logger.exception("Redis rate limiter is unavailable")
            return JSONResponse(
                status_code=503,
                content={"detail": "Rate limiting service unavailable"},
            )

        reset_at = (current_window + 1) * self.window_seconds
        headers = {
            "X-RateLimit-Limit": str(self.limit),
            "X-RateLimit-Remaining": str(max(0, self.limit - count)),
            "X-RateLimit-Reset": str(reset_at),
        }
        if count > self.limit:
            headers["Retry-After"] = str(max(1, reset_at - int(time.time())))
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded"},
                headers=headers,
            )

        response = await call_next(request)
        response.headers.update(headers)
        return response

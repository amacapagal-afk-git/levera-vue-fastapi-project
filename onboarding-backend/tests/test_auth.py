import sys
import unittest
from http.cookies import SimpleCookie
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from fastapi import HTTPException, Response

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from routes import login_for_access_token


class LoginForAccessTokenTests(unittest.TestCase):
    def test_returns_access_token_and_sets_refresh_cookie(self) -> None:
        user = SimpleNamespace(id=1, username="alice")
        form_data = SimpleNamespace(username="alice", password="correct-password")
        db = Mock()
        response = Response()

        with (
            patch("routes.authenticate_user", return_value=user),
            patch(
                "routes.create_refresh_token",
                return_value=("refresh-token", 2_000_000_000),
            ),
            patch("routes.hash_refresh_token", return_value="hashed-refresh-token"),
            patch("routes.create_access_token", return_value="access-token"),
        ):
            result = login_for_access_token(response, form_data, db)

        self.assertEqual(result["access_token"], "access-token")
        self.assertEqual(result["token_type"], "bearer")
        self.assertGreater(result["expires_in"], 0)
        db.add.assert_called_once()
        db.commit.assert_called_once()

        refresh_cookie = SimpleCookie(response.headers["set-cookie"])["refresh_token"]
        self.assertEqual(refresh_cookie.value, "refresh-token")
        self.assertTrue(refresh_cookie["httponly"])
        self.assertEqual(refresh_cookie["path"], "/auth")

    def test_rejects_invalid_credentials(self) -> None:
        form_data = SimpleNamespace(username="alice", password="wrong-password")
        db = Mock()

        with patch("routes.authenticate_user", return_value=False):
            with self.assertRaises(HTTPException) as raised:
                login_for_access_token(Response(), form_data, db)

        self.assertEqual(raised.exception.status_code, 401)
        self.assertEqual(raised.exception.detail, "Incorrect username or password")
        db.add.assert_not_called()
        db.commit.assert_not_called()


if __name__ == "__main__":
    unittest.main()

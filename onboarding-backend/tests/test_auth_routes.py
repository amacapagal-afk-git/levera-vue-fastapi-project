import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient
from jose import jwt
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from authentication import get_db
from database import Base
from model import RefreshToken, User
from routes import router
from utils import (
    ALGORITHM,
    ACCESS_TOKEN_EXPIRES,
    REFRESH_COOKIE_NAME,
    SECRET_KEY,
    create_access_token,
    get_password_hash,
    hash_refresh_token,
    verify_password,
)


class AuthRoutesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        cls.SessionLocal = sessionmaker(bind=cls.engine)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.engine.dispose()

    def setUp(self) -> None:
        Base.metadata.create_all(bind=self.engine)

        app = FastAPI()
        app.include_router(router, prefix="/auth")

        def override_get_db():
            db = self.SessionLocal()
            try:
                yield db
            finally:
                db.close()

        app.dependency_overrides[get_db] = override_get_db
        self.client = TestClient(app)

    def tearDown(self) -> None:
        self.client.close()
        Base.metadata.drop_all(bind=self.engine)

    @staticmethod
    def user_payload(**overrides: str) -> dict[str, str]:
        payload = {
            "first_name": "Alice",
            "last_name": "Example",
            "email": "alice@example.test",
            "phone_number": "555-0100",
            "username": "alice",
            "password": "correct-password",
        }
        payload.update(overrides)
        return payload

    def register_user(self, **overrides: str) -> dict:
        response = self.client.post("/auth/signup", json=self.user_payload(**overrides))
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()

    def login(self, password: str = "correct-password"):
        return self.client.post(
            "/auth/token",
            data={"username": "alice", "password": password},
        )

    def refresh_with_cookie(self, token: str):
        self.client.cookies.set(REFRESH_COOKIE_NAME, token, path="/auth")
        return self.client.post("/auth/refresh")

    def test_signup_hashes_password_and_returns_public_user_data(self) -> None:
        response = self.client.post(
            "/auth/signup",
            json=self.user_payload(),
        )

        self.assertEqual(response.status_code, 200)
        result = response.json()
        self.assertEqual(result["username"], "alice")
        self.assertNotIn("password", result)
        self.assertNotIn("hashed_password", result)

        with self.SessionLocal() as db:
            user = db.query(User).filter(User.username == "alice").one()
            self.assertTrue(verify_password("correct-password", user.hashed_password))
            self.assertNotEqual(user.hashed_password, "correct-password")

    def test_signup_rejects_duplicate_username_and_email(self) -> None:
        self.register_user()

        duplicate_username = self.client.post(
            "/auth/signup",
            json=self.user_payload(email="another@example.test"),
        )
        duplicate_email = self.client.post(
            "/auth/signup",
            json=self.user_payload(username="another"),
        )

        self.assertEqual(duplicate_username.status_code, 400)
        self.assertEqual(duplicate_username.json()["detail"], "Username already registered")
        self.assertEqual(duplicate_email.status_code, 400)
        self.assertEqual(duplicate_email.json()["detail"], "Email already registered")

    def test_oauth2_password_login_returns_access_token_and_refresh_cookie(self) -> None:
        self.register_user()

        response = self.login()

        self.assertEqual(response.status_code, 200, response.text)
        token_data = response.json()
        self.assertEqual(token_data["token_type"], "bearer")
        self.assertEqual(token_data["expires_in"], ACCESS_TOKEN_EXPIRES * 60)
        claims = jwt.decode(
            token_data["access_token"],
            SECRET_KEY,
            algorithms=[ALGORITHM],
        )
        self.assertEqual(claims["sub"], "alice")
        self.assertEqual(claims["token_type"], "access")
        self.assertIn("jti", claims)
        self.assertEqual(response.cookies[REFRESH_COOKIE_NAME], self.client.cookies[REFRESH_COOKIE_NAME])

        cookie_header = response.headers["set-cookie"].lower()
        self.assertIn("httponly", cookie_header)
        self.assertIn("path=/auth", cookie_header)

        with self.SessionLocal() as db:
            stored_token = db.query(RefreshToken).one()
            self.assertEqual(
                stored_token.token_hash,
                hash_refresh_token(response.cookies[REFRESH_COOKIE_NAME]),
            )
            self.assertFalse(stored_token.revoked)

    def test_oauth2_password_login_rejects_invalid_credentials(self) -> None:
        self.register_user()

        wrong_password = self.login(password="incorrect")
        unknown_user = self.client.post(
            "/auth/token",
            data={"username": "nobody", "password": "correct-password"},
        )

        for response in (wrong_password, unknown_user):
            with self.subTest(body=response.text):
                self.assertEqual(response.status_code, 401)
                self.assertEqual(response.json()["detail"], "Incorrect username or password")
                self.assertEqual(response.headers["www-authenticate"], "Bearer")
                self.assertNotIn(REFRESH_COOKIE_NAME, response.cookies)
        with self.SessionLocal() as db:
            self.assertEqual(db.query(RefreshToken).count(), 0)

    def test_oauth2_bearer_token_authenticates_current_user(self) -> None:
        self.register_user()
        token_response = self.login()

        response = self.client.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {token_response.json()['access_token']}"},
        )

        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["username"], "alice")
        self.assertNotIn("hashed_password", response.json())

    def test_oauth2_bearer_dependency_rejects_missing_or_invalid_tokens(self) -> None:
        self.register_user()
        expired_token = create_access_token(
            {"sub": "alice"},
            expires_delta=timedelta(seconds=-1),
        )
        wrong_type_token = jwt.encode(
            {
                "sub": "alice",
                "token_type": "refresh",
                "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
            },
            SECRET_KEY,
            algorithm=ALGORITHM,
        )
        no_subject_token = jwt.encode(
            {
                "token_type": "access",
                "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
            },
            SECRET_KEY,
            algorithm=ALGORITHM,
        )
        wrong_signature_token = jwt.encode(
            {
                "sub": "alice",
                "token_type": "access",
                "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
            },
            "not-the-configured-secret",
            algorithm=ALGORITHM,
        )
        unknown_user_token = create_access_token({"sub": "nobody"})

        responses = [
            self.client.get("/auth/me"),
            self.client.get("/auth/me", headers={"Authorization": "Basic not-a-token"}),
            self.client.get("/auth/me", headers={"Authorization": "Bearer not-a-jwt"}),
            self.client.get("/auth/me", headers={"Authorization": f"Bearer {expired_token}"}),
            self.client.get("/auth/me", headers={"Authorization": f"Bearer {wrong_type_token}"}),
            self.client.get("/auth/me", headers={"Authorization": f"Bearer {no_subject_token}"}),
            self.client.get("/auth/me", headers={"Authorization": f"Bearer {wrong_signature_token}"}),
            self.client.get("/auth/me", headers={"Authorization": f"Bearer {unknown_user_token}"}),
        ]

        for response in responses:
            with self.subTest(status=response.status_code, body=response.text):
                self.assertEqual(response.status_code, 401)

    def test_refresh_rotates_refresh_token_and_invalidates_old_token(self) -> None:
        self.register_user()
        login_response = self.login()
        old_refresh_token = login_response.cookies[REFRESH_COOKIE_NAME]

        refresh_response = self.client.post("/auth/refresh")

        self.assertEqual(refresh_response.status_code, 200, refresh_response.text)
        self.assertNotEqual(
            refresh_response.cookies[REFRESH_COOKIE_NAME],
            old_refresh_token,
        )
        self.assertEqual(refresh_response.json()["token_type"], "bearer")
        with self.SessionLocal() as db:
            stored_tokens = db.query(RefreshToken).order_by(RefreshToken.id).all()
            self.assertEqual(len(stored_tokens), 2)
            self.assertTrue(stored_tokens[0].revoked)
            self.assertFalse(stored_tokens[1].revoked)

        replay_response = self.refresh_with_cookie(old_refresh_token)
        self.assertEqual(replay_response.status_code, 401)

    def test_refresh_rejects_missing_unknown_expired_and_revoked_tokens(self) -> None:
        missing = self.client.post("/auth/refresh")
        unknown = self.refresh_with_cookie("not-stored")

        with self.SessionLocal() as db:
            user = User(
                first_name="Alice",
                last_name="Example",
                email="alice@example.test",
                phone_number="555-0100",
                username="alice",
                hashed_password=get_password_hash("correct-password"),
            )
            db.add(user)
            db.flush()
            expired_token = "expired-refresh-token"
            revoked_token = "revoked-refresh-token"
            db.add_all(
                [
                    RefreshToken(
                        user_id=user.id,
                        token_hash=hash_refresh_token(expired_token),
                        expires_at=1,
                    ),
                    RefreshToken(
                        user_id=user.id,
                        token_hash=hash_refresh_token(revoked_token),
                        expires_at=2_000_000_000,
                        revoked=True,
                    ),
                ]
            )
            db.commit()

        expired = self.refresh_with_cookie(expired_token)
        revoked = self.refresh_with_cookie(revoked_token)

        for response in (missing, unknown, expired, revoked):
            with self.subTest(body=response.text):
                self.assertEqual(response.status_code, 401)
                self.assertEqual(
                    response.json()["detail"],
                    "Invalid or expired refresh token",
                )

    def test_logout_revokes_refresh_token_and_deletes_cookie(self) -> None:
        self.register_user()
        self.login()
        refresh_token = self.client.cookies[REFRESH_COOKIE_NAME]

        response = self.client.post("/auth/logout")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Logged out"})
        self.assertIn("max-age=0", response.headers["set-cookie"].lower())
        with self.SessionLocal() as db:
            stored_token = db.query(RefreshToken).one()
            self.assertEqual(stored_token.token_hash, hash_refresh_token(refresh_token))
            self.assertTrue(stored_token.revoked)

    def test_logout_without_refresh_cookie_succeeds(self) -> None:
        response = self.client.post("/auth/logout")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Logged out"})


if __name__ == "__main__":
    unittest.main()

from datetime import datetime, timezone

from datetime import datetime, timezone

from fastapi import APIRouter, Cookie, Depends, HTTPException, Response, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from authentication import (
    authenticate_user,
    get_current_user,
    get_db,
    get_user_by_username,
)
from model import RefreshToken, User
from schemas import Token, UserCreate, UserResponse
from utils import (
    ACCESS_TOKEN_EXPIRES,
    REFRESH_COOKIE_NAME,
    REFRESH_COOKIE_SECURE,
    REFRESH_TOKEN_EXPIRES_SECONDS,
    create_access_token,
    create_refresh_token,
    get_password_hash,
    hash_refresh_token,
)

router = APIRouter()


@router.post("/token", response_model=Token)
def login_for_access_token(
    response: Response,
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    refresh_token, expires_at = create_refresh_token()
    db.add(
        RefreshToken(
            user_id=user.id,
            token_hash=hash_refresh_token(refresh_token),
            expires_at=expires_at,
        )
    )
    db.commit()
    _set_refresh_cookie(response, refresh_token)

    access_token = create_access_token(data={"sub": user.username})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_EXPIRES * 60,
    }


@router.post("/signup", response_model=UserResponse)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    if get_user_by_username(db, username=user.username):
        raise HTTPException(status_code=400, detail="Username already registered")
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    user_data = user.model_dump(exclude={"password"})
    db_user = User(**user_data, hashed_password=get_password_hash(user.password))
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.get("/me", response_model=UserResponse)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user


@router.post("/refresh", response_model=Token)
def refresh_access_token(
    response: Response,
    refresh_token: str | None = Cookie(default=None, alias=REFRESH_COOKIE_NAME),
    db: Session = Depends(get_db),
):
    if not refresh_token:
        raise _invalid_refresh_token()

    now = int(datetime.now(timezone.utc).timestamp())
    token_hash = hash_refresh_token(refresh_token)
    stored_token = (
        db.query(RefreshToken)
        .filter(RefreshToken.token_hash == token_hash)
        .first()
    )
    if (
        stored_token is None
        or stored_token.revoked
        or stored_token.expires_at <= now
    ):
        raise _invalid_refresh_token()

    consumed = (
        db.query(RefreshToken)
        .filter(
            RefreshToken.id == stored_token.id,
            RefreshToken.revoked.is_(False),
            RefreshToken.expires_at > now,
        )
        .update({RefreshToken.revoked: True}, synchronize_session=False)
    )
    if consumed != 1:
        db.rollback()
        raise _invalid_refresh_token()

    user = db.query(User).filter(User.id == stored_token.user_id).first()
    if user is None:
        db.commit()
        raise _invalid_refresh_token()

    new_refresh_token, expires_at = create_refresh_token()
    db.add(
        RefreshToken(
            user_id=user.id,
            token_hash=hash_refresh_token(new_refresh_token),
            expires_at=expires_at,
        )
    )
    db.commit()
    _set_refresh_cookie(response, new_refresh_token)

    return {
        "access_token": create_access_token(data={"sub": user.username}),
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_EXPIRES * 60,
    }


@router.post("/logout")
def logout(
    response: Response,
    refresh_token: str | None = Cookie(default=None, alias=REFRESH_COOKIE_NAME),
    db: Session = Depends(get_db),
):
    if refresh_token:
        db.query(RefreshToken).filter(
            RefreshToken.token_hash == hash_refresh_token(refresh_token),
            RefreshToken.revoked.is_(False),
        ).update({RefreshToken.revoked: True}, synchronize_session=False)
        db.commit()

    response.delete_cookie(
        key=REFRESH_COOKIE_NAME,
        path="/auth",
        httponly=True,
        secure=REFRESH_COOKIE_SECURE,
        samesite="lax",
    )
    return {"message": "Logged out"}


def _set_refresh_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key=REFRESH_COOKIE_NAME,
        value=token,
        max_age=REFRESH_TOKEN_EXPIRES_SECONDS,
        httponly=True,
        secure=REFRESH_COOKIE_SECURE,
        samesite="lax",
        path="/auth",
    )


def _invalid_refresh_token() -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired refresh token",
        headers={"WWW-Authenticate": "Bearer"},
    )
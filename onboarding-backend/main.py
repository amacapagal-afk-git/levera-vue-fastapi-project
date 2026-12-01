import os
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import model
from authentication import get_db
from database import engine
from routes import router as auth_router
from schemas import UserCreate, UserResponse, UserUpdate
from utils import get_password_hash

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
model.Base.metadata.create_all(bind=engine)
app.include_router(auth_router, prefix="/auth", tags=["auth"])

db_dependency = Annotated[Session, Depends(get_db)]


@app.get("/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: db_dependency):
    db_user = db.query(model.User).filter(model.User.id == user_id).first()

    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@app.post("/users/")
async def create_user(user: UserCreate, db: db_dependency):
    user_data = user.model_dump(exclude={"password"})
    db_user = model.User(
        **user_data,
        hashed_password=get_password_hash(user.password),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return {"message": "User created successfully"}


@app.put("/users/{user_id}")
async def update_user(user_id: int, user: UserUpdate, db: db_dependency):
    db_user = db.query(model.User).filter(model.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    updates = user.model_dump(exclude_unset=True)
    password = updates.pop("password", None)

    for key, value in updates.items():
        setattr(db_user, key, value)
    if password is not None:
        db_user.hashed_password = get_password_hash(password)
        db.query(model.RefreshToken).filter(
            model.RefreshToken.user_id == user_id,
            model.RefreshToken.revoked.is_(False),
        ).update(
            {model.RefreshToken.revoked: True},
            synchronize_session=False,
        )
    db.commit()
    return {"message": "User updated successfully"}


@app.delete("/users/{user_id}")
async def delete_user(user_id: int, db: db_dependency):
    db_user = db.query(model.User).filter(model.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db.query(model.RefreshToken).filter(
        model.RefreshToken.user_id == user_id
    ).delete(synchronize_session=False)
    db.delete(db_user)
    db.commit()
    return {"message": "User deleted successfully"}

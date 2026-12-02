from pydantic import BaseModel, ConfigDict

class UserBase(BaseModel):
    first_name: str
    last_name: str
    email: str
    phone_number: str
    username: str

class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    phone_number: str
    username: str
    password: str

class UserUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone_number: str | None = None
    username: str | None = None
    password: str | None = None

class UserResponse(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

class TokenData(BaseModel):
    username: str | None = None

class Token(BaseModel):
    access_token: str
    token_type: str
    expires_in: int
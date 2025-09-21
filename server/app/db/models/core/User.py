from beanie import Document, PydanticObjectId
from pydantic import BaseModel, EmailStr, Field
from enum import Enum

class UserRole(Enum):
    USER = "user"
    ELEVATED = "elevated"
    ADMIN = "admin"

class UserDB(Document):
    email: EmailStr
    hashed_password: str
    id: PydanticObjectId = Field(default_factory=PydanticObjectId, alias="_id")
    role: UserRole = Field(default_factory=lambda : UserRole.USER)

    class Settings:
        name = "users"

class UserOut(BaseModel):
    email: EmailStr
    id: PydanticObjectId

    class Config:
        from_attributes = True

class UserAuth(BaseModel):
    email: EmailStr
    password: str

class TokenSchema(BaseModel):
    access_token: str
    refresh_token: str

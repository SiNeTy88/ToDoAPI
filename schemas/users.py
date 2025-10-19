from pydantic import BaseModel, EmailStr

class UserIN(BaseModel):
    username: str
    password: str
    email: EmailStr
    full_name: str | None = None

class UserOUT(BaseModel):
    username: str
    email: EmailStr
    full_name: str | None = None
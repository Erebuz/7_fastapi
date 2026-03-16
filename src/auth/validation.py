from pydantic import BaseModel, EmailStr, Field


class UserRegistrationRequest(BaseModel):
    username: str = EmailStr()
    password: str = Field(min_length=4)


class UserLoginRequest(BaseModel):
    username: str = EmailStr()
    password: str = Field(min_length=4)

from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    email: EmailStr
    course: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=16, le=100)


class StudentResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    course: str
    age: int


class LoginRequest(BaseModel):
    username: str
    password: str
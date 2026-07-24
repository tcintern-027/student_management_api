from datetime import datetime
from pydantic import BaseModel, EmailStr


# -----------------------
# User Schemas
# -----------------------

class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


# -----------------------
# Student Schemas
# -----------------------

class StudentCreate(BaseModel):
    name: str
    age: int
    department: str


class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    department: str
    created_at: datetime
    user_id: int

    class Config:
        from_attributes = True

class ChatRequest(BaseModel):
    prompt: str


class ChatResponse(BaseModel):
    response: str
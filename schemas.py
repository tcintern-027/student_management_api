from datetime import datetime
from pydantic import BaseModel


class StudentCreate(BaseModel):
    id: int
    name: str
    age: int
    department: str


class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    department: str
    created_at: datetime

    class Config:
        from_attributes = True
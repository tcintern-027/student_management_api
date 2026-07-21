from pydantic import BaseModel, Field


class Student(BaseModel):
    id: int
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(gt=0, lt=100)
    department: str
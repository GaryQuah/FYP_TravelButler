from pydantic import BaseModel, Field
from typing import List, Optional


# model for human
class Human(BaseModel):
    id: str = Field(..., alias="id")
    gender: str = Field(..., alias="gender")
    name:str = Field(..., alias="name")

class Student(Human):
    grades:str = Field(..., alias="grades")

class Teacher(Human):
    # Stores the list of student ids taught by the teacher
    Students:List[str] = Field(..., alias="Students")







from pydantic import BaseModel, ConfigDict
from typing import Optional

class StudentBase(BaseModel):
    full_name: str
    email: str
    major: Optional[str] = None
    gpa: Optional[float] = None

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

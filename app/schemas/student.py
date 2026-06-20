from pydantic import BaseModel
from datetime import date

class StudentCreate(BaseModel):
    user_id: int
    roll_number: str
    department: str
    college: str
    year: int
    cgpa: float = 0.0
    phone: str | None = None
    dob: date | None = None

class StudentUpdate(BaseModel):
    department: str | None = None
    year: int | None = None
    cgpa: float | None = None
    phone: str | None = None
    dob: date | None = None

class StudentOut(BaseModel):
    id: int
    user_id: int
    roll_number: str
    department: str
    college: str
    year: int
    cgpa: float
    phone: str | None
    dob: date | None

    class Config:
        from_attributes = True

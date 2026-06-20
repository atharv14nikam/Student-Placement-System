from pydantic import BaseModel
from datetime import date

class AttendanceCreate(BaseModel):
    student_id: int
    date: date
    session: str
    is_present: bool

class AttendanceOut(BaseModel):
    id: int
    student_id: int
    date: date
    session: str
    is_present: bool
    marked_by: int

    class Config:
        from_attributes = True

class AttendanceSummary(BaseModel):
    student_id: int
    total_sessions: int
    present: int
    absent: int
    percentage: float

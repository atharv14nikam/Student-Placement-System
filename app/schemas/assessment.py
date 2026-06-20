from pydantic import BaseModel
from datetime import date

class AssessmentCreate(BaseModel):
    student_id: int
    title: str
    subject: str
    score: float
    max_score: float
    date: date
    feedback: str | None = None

class AssessmentOut(BaseModel):
    id: int
    student_id: int
    title: str
    subject: str
    score: float
    max_score: float
    date: date
    feedback: str | None
    assessed_by: int

    class Config:
        from_attributes = True

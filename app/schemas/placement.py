from pydantic import BaseModel
from datetime import date
from app.models.placement import ApplicationStatus

class DriveCreate(BaseModel):
    company_name: str
    role: str
    package: float | None = None
    drive_date: date
    eligibility_cgpa: float = 0.0
    description: str | None = None

class DriveOut(BaseModel):
    id: int
    company_name: str
    role: str
    package: float | None
    drive_date: date
    eligibility_cgpa: float
    description: str | None
    created_by: int

    class Config:
        from_attributes = True

class ApplicationCreate(BaseModel):
    student_id: int
    drive_id: int

class ApplicationUpdate(BaseModel):
    status: ApplicationStatus
    interview_feedback: str | None = None
    offer_letter: str | None = None

class ApplicationOut(BaseModel):
    id: int
    student_id: int
    drive_id: int
    status: ApplicationStatus
    interview_feedback: str | None
    offer_letter: str | None

    class Config:
        from_attributes = True

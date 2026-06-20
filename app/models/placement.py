from sqlalchemy import Column, Integer, String, Date, Float, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.database import Base
import enum

class ApplicationStatus(str, enum.Enum):
    applied = "applied"
    shortlisted = "shortlisted"
    interviewed = "interviewed"
    selected = "selected"
    rejected = "rejected"

class PlacementDrive(Base):
    __tablename__ = "placement_drives"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, nullable=False)
    role = Column(String, nullable=False)
    package = Column(Float, nullable=True)  # LPA
    drive_date = Column(Date, nullable=False)
    eligibility_cgpa = Column(Float, default=0.0)
    description = Column(String, nullable=True)
    created_by = Column(Integer, ForeignKey("users.id"))

    applications = relationship("PlacementApplication", back_populates="drive")


class PlacementApplication(Base):
    __tablename__ = "placement_applications"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    drive_id = Column(Integer, ForeignKey("placement_drives.id"))
    status = Column(Enum(ApplicationStatus), default=ApplicationStatus.applied)
    interview_feedback = Column(String, nullable=True)
    offer_letter = Column(String, nullable=True)  # file path or URL

    student = relationship("Student", back_populates="placements")
    drive = relationship("PlacementDrive", back_populates="applications")

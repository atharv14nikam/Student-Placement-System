from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date
from sqlalchemy.orm import relationship
from app.database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    roll_number = Column(String, unique=True, nullable=False)
    department = Column(String, nullable=False)
    college = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    cgpa = Column(Float, default=0.0)
    phone = Column(String, nullable=True)
    dob = Column(Date, nullable=True)

    user = relationship("User", backref="student_profile")
    attendances = relationship("Attendance", back_populates="student")
    assessments = relationship("Assessment", back_populates="student")
    placements = relationship("PlacementApplication", back_populates="student")

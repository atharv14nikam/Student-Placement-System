from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    date = Column(Date, nullable=False)
    session = Column(String, nullable=False)  # e.g., "Morning", "Afternoon"
    is_present = Column(Boolean, default=False)
    marked_by = Column(Integer, ForeignKey("users.id"))  # trainer's user id

    student = relationship("Student", back_populates="attendances")

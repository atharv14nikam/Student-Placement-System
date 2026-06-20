from sqlalchemy import Column, Integer, String, Boolean, Enum
from app.database import Base
import enum

class UserRole(str, enum.Enum):
    admin = "admin"
    trainer = "trainer"
    student = "student"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False, default=UserRole.student)
    college = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    security_question = Column(String, nullable=True)
    security_answer = Column(String, nullable=True)  # stored as hash

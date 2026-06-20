from pydantic import BaseModel, EmailStr
from app.models.user import UserRole

class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: UserRole = UserRole.student
    college: str | None = None
    security_question: str | None = None
    security_answer: str | None = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: int | None = None
    role: str | None = None

class UserOut(BaseModel):
    id: int
    full_name: str
    email: str
    role: UserRole
    college: str | None
    is_active: bool

    class Config:
        from_attributes = True

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class VerifyAnswerRequest(BaseModel):
    email: EmailStr
    security_answer: str
    new_password: str

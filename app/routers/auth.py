from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas.auth import UserRegister, Token, UserOut, ForgotPasswordRequest, VerifyAnswerRequest
from app.utils.auth import hash_password, verify_password, create_access_token
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["Auth"])

SECURITY_QUESTIONS = [
    "What is your mother's maiden name?",
    "What was the name of your first pet?",
    "What city were you born in?",
    "What is your favourite teacher's name?",
    "What was your childhood nickname?",
]

@router.get("/security-questions")
def get_security_questions():
    return {"questions": SECURITY_QUESTIONS}

@router.post("/register", response_model=UserOut, status_code=201)
def register(payload: UserRegister, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(
        full_name=payload.full_name,
        email=payload.email,
        hashed_password=hash_password(payload.password),
        role=payload.role,
        college=payload.college,
        security_question=payload.security_question,
        security_answer=hash_password(payload.security_answer.lower().strip()) if payload.security_answer else None,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_access_token({"sub": str(user.id), "role": user.role})
    return {"access_token": token, "token_type": "bearer"}

@router.get("/me", response_model=UserOut)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.post("/forgot-password/get-question")
def get_question(payload: ForgotPasswordRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="Email not found")
    if not user.security_question:
        raise HTTPException(status_code=400, detail="No security question set for this account")
    return {"security_question": user.security_question}

@router.post("/forgot-password/reset")
def reset_password(payload: VerifyAnswerRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="Email not found")
    if not user.security_answer:
        raise HTTPException(status_code=400, detail="No security answer set for this account")
    if not verify_password(payload.security_answer.lower().strip(), user.security_answer):
        raise HTTPException(status_code=400, detail="Incorrect answer")
    user.hashed_password = hash_password(payload.new_password)
    db.commit()
    return {"message": "Password reset successful! Please login with your new password."}

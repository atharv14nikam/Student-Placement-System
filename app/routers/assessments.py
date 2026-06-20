from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.assessment import Assessment
from app.schemas.assessment import AssessmentCreate, AssessmentOut
from app.utils.dependencies import require_trainer_or_admin, get_current_user
from app.models.user import User

router = APIRouter(prefix="/assessments", tags=["Assessments"])

@router.post("/", response_model=AssessmentOut, status_code=201)
def create_assessment(
    payload: AssessmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_trainer_or_admin)
):
    assessment = Assessment(**payload.model_dump(), assessed_by=current_user.id)
    db.add(assessment)
    db.commit()
    db.refresh(assessment)
    return assessment

@router.get("/student/{student_id}", response_model=list[AssessmentOut])
def get_assessments(
    student_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user)
):
    return db.query(Assessment).filter(Assessment.student_id == student_id).all()

@router.get("/{assessment_id}", response_model=AssessmentOut)
def get_assessment(
    assessment_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user)
):
    record = db.query(Assessment).filter(Assessment.id == assessment_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Assessment not found")
    return record

@router.delete("/{assessment_id}", status_code=204)
def delete_assessment(
    assessment_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_trainer_or_admin)
):
    record = db.query(Assessment).filter(Assessment.id == assessment_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Assessment not found")
    db.delete(record)
    db.commit()

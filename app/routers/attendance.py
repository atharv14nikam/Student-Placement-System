from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceCreate, AttendanceOut, AttendanceSummary
from app.utils.dependencies import require_trainer_or_admin, get_current_user
from app.models.user import User

router = APIRouter(prefix="/attendance", tags=["Attendance"])

@router.post("/", response_model=AttendanceOut, status_code=201)
def mark_attendance(
    payload: AttendanceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_trainer_or_admin)
):
    record = Attendance(**payload.model_dump(), marked_by=current_user.id)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

@router.get("/student/{student_id}", response_model=list[AttendanceOut])
def get_attendance(
    student_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user)
):
    return db.query(Attendance).filter(Attendance.student_id == student_id).all()

@router.get("/student/{student_id}/summary", response_model=AttendanceSummary)
def attendance_summary(
    student_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user)
):
    records = db.query(Attendance).filter(Attendance.student_id == student_id).all()
    total = len(records)
    present = sum(1 for r in records if r.is_present)
    absent = total - present
    percentage = (present / total * 100) if total > 0 else 0.0
    return AttendanceSummary(
        student_id=student_id,
        total_sessions=total,
        present=present,
        absent=absent,
        percentage=round(percentage, 2)
    )

@router.delete("/{record_id}", status_code=204)
def delete_attendance(
    record_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_trainer_or_admin)
):
    record = db.query(Attendance).filter(Attendance.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    db.delete(record)
    db.commit()

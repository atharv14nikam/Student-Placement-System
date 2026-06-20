from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.student import Student
from app.models.attendance import Attendance
from app.models.assessment import Assessment
from app.models.placement import PlacementApplication, ApplicationStatus
from app.utils.dependencies import require_trainer_or_admin
from app.models.user import User

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/overview")
def overview(db: Session = Depends(get_db), _: User = Depends(require_trainer_or_admin)):
    total_students = db.query(Student).count()
    total_assessments = db.query(Assessment).count()
    total_placed = db.query(PlacementApplication).filter(
        PlacementApplication.status == ApplicationStatus.selected
    ).count()
    avg_cgpa = db.query(func.avg(Student.cgpa)).scalar() or 0.0

    return {
        "total_students": total_students,
        "total_assessments": total_assessments,
        "total_placed": total_placed,
        "average_cgpa": round(avg_cgpa, 2),
    }

@router.get("/attendance/college")
def attendance_by_college(db: Session = Depends(get_db), _: User = Depends(require_trainer_or_admin)):
    students = db.query(Student).all()
    result = {}
    for student in students:
        records = db.query(Attendance).filter(Attendance.student_id == student.id).all()
        total = len(records)
        present = sum(1 for r in records if r.is_present)
        college = student.college
        if college not in result:
            result[college] = {"total": 0, "present": 0}
        result[college]["total"] += total
        result[college]["present"] += present

    return {
        college: {
            "percentage": round(v["present"] / v["total"] * 100, 2) if v["total"] > 0 else 0
        }
        for college, v in result.items()
    }

@router.get("/placements/summary")
def placement_summary(db: Session = Depends(get_db), _: User = Depends(require_trainer_or_admin)):
    statuses = [s.value for s in ApplicationStatus]
    result = {}
    for status in statuses:
        count = db.query(PlacementApplication).filter(
            PlacementApplication.status == status
        ).count()
        result[status] = count
    return result

@router.get("/performance/student/{student_id}")
def student_performance(
    student_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_trainer_or_admin)
):
    assessments = db.query(Assessment).filter(Assessment.student_id == student_id).all()
    if not assessments:
        return {"student_id": student_id, "average_score_percentage": 0, "assessments": []}

    scores = [
        {
            "title": a.title,
            "subject": a.subject,
            "percentage": round(a.score / a.max_score * 100, 2)
        }
        for a in assessments
    ]
    avg = sum(s["percentage"] for s in scores) / len(scores)
    return {
        "student_id": student_id,
        "average_score_percentage": round(avg, 2),
        "assessments": scores
    }

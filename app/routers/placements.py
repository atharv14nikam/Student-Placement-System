from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.placement import PlacementDrive, PlacementApplication
from app.schemas.placement import DriveCreate, DriveOut, ApplicationCreate, ApplicationUpdate, ApplicationOut
from app.utils.dependencies import require_admin, require_trainer_or_admin, get_current_user
from app.models.user import User

router = APIRouter(prefix="/placements", tags=["Placements"])

# --- Drives ---

@router.post("/drives", response_model=DriveOut, status_code=201)
def create_drive(
    payload: DriveCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_trainer_or_admin)
):
    drive = PlacementDrive(**payload.model_dump(), created_by=current_user.id)
    db.add(drive)
    db.commit()
    db.refresh(drive)
    return drive

@router.get("/drives", response_model=list[DriveOut])
def list_drives(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    return db.query(PlacementDrive).all()

@router.get("/drives/{drive_id}", response_model=DriveOut)
def get_drive(drive_id: int, db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    drive = db.query(PlacementDrive).filter(PlacementDrive.id == drive_id).first()
    if not drive:
        raise HTTPException(status_code=404, detail="Drive not found")
    return drive

# --- Applications ---

@router.post("/apply", response_model=ApplicationOut, status_code=201)
def apply_to_drive(
    payload: ApplicationCreate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user)
):
    existing = db.query(PlacementApplication).filter(
        PlacementApplication.student_id == payload.student_id,
        PlacementApplication.drive_id == payload.drive_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Already applied")
    app = PlacementApplication(**payload.model_dump())
    db.add(app)
    db.commit()
    db.refresh(app)
    return app

@router.put("/applications/{app_id}", response_model=ApplicationOut)
def update_application(
    app_id: int,
    payload: ApplicationUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_trainer_or_admin)
):
    app = db.query(PlacementApplication).filter(PlacementApplication.id == app_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(app, key, value)
    db.commit()
    db.refresh(app)
    return app

@router.get("/applications/student/{student_id}", response_model=list[ApplicationOut])
def student_applications(
    student_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user)
):
    return db.query(PlacementApplication).filter(
        PlacementApplication.student_id == student_id
    ).all()

@router.get("/applications/drive/{drive_id}", response_model=list[ApplicationOut])
def drive_applications(
    drive_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_trainer_or_admin)
):
    return db.query(PlacementApplication).filter(
        PlacementApplication.drive_id == drive_id
    ).all()

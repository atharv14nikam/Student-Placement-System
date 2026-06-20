from fastapi import FastAPI
from app.database import Base, engine
from app.routers import auth, students, attendance, assessments, placements, analytics

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Placement Management System",
    description="A FastAPI app for managing student profiles, attendance, assessments, and placement drives across colleges.",
    version="1.0.0"
)

# Register all routers
app.include_router(auth.router)
app.include_router(students.router)
app.include_router(attendance.router)
app.include_router(assessments.router)
app.include_router(placements.router)
app.include_router(analytics.router)

@app.get("/", tags=["Root"])
def root():
    return {"message": "Student Placement Management System API is running!"}

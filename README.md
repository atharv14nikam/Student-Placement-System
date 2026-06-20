# Student Placement Management System

A FastAPI application with JWT authentication for managing students, attendance, assessments, and placement drives across multiple colleges.

## Team Roles

| Member | Module | Files to work on |
|--------|--------|-----------------|
| Member 1 (You) | Auth + Core Setup | `app/main.py`, `app/database.py`, `app/utils/`, `app/routers/auth.py` |
| Member 2 | Student Management | `app/models/student.py`, `app/schemas/student.py`, `app/routers/students.py` |
| Member 3 | Attendance + Assessment | `app/models/attendance.py`, `app/models/assessment.py`, `app/routers/attendance.py`, `app/routers/assessments.py` |
| Member 4 | Placement Drives | `app/models/placement.py`, `app/schemas/placement.py`, `app/routers/placements.py` |
| Member 5 | Analytics + Dashboard | `app/routers/analytics.py` |

---

## Setup Instructions

### 1. Clone the repo and create a virtual environment
```bash
git clone <your-repo-url>
cd student_placement_system
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the server
```bash
uvicorn app.main:app --reload
```

### 4. Open API docs
```
http://localhost:8000/docs
```

---

## API Endpoints

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and get JWT token |
| GET | `/auth/me` | Get current logged-in user |

### Students
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/students/` | Create student profile |
| GET | `/students/` | List all students (filter by college/dept) |
| GET | `/students/{id}` | Get student by ID |
| PUT | `/students/{id}` | Update student |
| DELETE | `/students/{id}` | Delete student |

### Attendance
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/attendance/` | Mark attendance |
| GET | `/attendance/student/{id}` | Get attendance records |
| GET | `/attendance/student/{id}/summary` | Get attendance % summary |
| DELETE | `/attendance/{id}` | Delete record |

### Assessments
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/assessments/` | Add assessment score |
| GET | `/assessments/student/{id}` | Get all assessments for student |
| GET | `/assessments/{id}` | Get specific assessment |
| DELETE | `/assessments/{id}` | Delete assessment |

### Placements
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/placements/drives` | Create placement drive |
| GET | `/placements/drives` | List all drives |
| GET | `/placements/drives/{id}` | Get drive details |
| POST | `/placements/apply` | Apply to a drive |
| PUT | `/placements/applications/{id}` | Update application status |
| GET | `/placements/applications/student/{id}` | Student's applications |
| GET | `/placements/applications/drive/{id}` | Applications for a drive |

### Analytics
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/analytics/overview` | System-wide stats |
| GET | `/analytics/attendance/college` | Attendance % by college |
| GET | `/analytics/placements/summary` | Placement status counts |
| GET | `/analytics/performance/student/{id}` | Student performance report |

---

## User Roles

| Role | Access |
|------|--------|
| `admin` | Full access to everything |
| `trainer` | Can mark attendance, add assessments, manage drives |
| `student` | Can view own data, apply to drives |

---

## Git Workflow

```bash
# Each member works on their own branch
git checkout -b feature/student-module

# After finishing, push and create a PR to main
git push origin feature/student-module
```

---

## Tech Stack

- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **SQLite** - Database (can switch to PostgreSQL)
- **JWT (python-jose)** - Authentication
- **Passlib (bcrypt)** - Password hashing
- **Pydantic** - Data validation

# Student Placement Management System

A full-stack web application built with FastAPI and Streamlit to manage 
student profiles, attendance, assessments, and placement drives across 
multiple colleges.

## Features
- JWT Authentication with 3 roles (Admin, Trainer, Student)
- Student profile management
- Attendance tracking with % calculation
- Assessment score tracking with feedback
- Placement drive management with application status tracking
- Real-time analytics dashboard
- Supabase cloud database (shared across team)

## Tech Stack
- Backend: FastAPI (Python)
- Frontend: Streamlit
- Database: Supabase (PostgreSQL)
- Auth: JWT Bearer Token
- ORM: SQLAlchemy

## How to Run
1. pip install -r requirements.txt
2. pip install psycopg2-binary bcrypt==4.0.1 streamlit requests
3. uvicorn app.main:app --reload
4. cd frontend && streamlit run app.py
5. Open http://localhost:8501

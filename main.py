from fastapi import FastAPI
import database
from models.department import Department
from models.student import Student
from models.course import Course
from models.enrollment import Enrollment
from router import student, enrollment

database.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Quản lý Sinh viên và Khóa học")

app.include_router(student.router)
app.include_router(enrollment.router)

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.student import Student
from models.course import Course
from models.enrollment import Enrollment

def get_student_detail(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Sinh viên không tồn tại."
        )
    
    courses = db.query(Course).join(
        Enrollment, Course.id == Enrollment.course_id
    ).filter(
        Enrollment.student_id == student_id
    ).all()

    return {
        "id": student.id,
        "full_name": student.full_name,
        "status": student.status,
        "department": student.department,  
        "courses": courses
    }
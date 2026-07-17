from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.student import Student
from models.course import Course
from models.enrollment import Enrollment
from schemas.enrollment import EnrollmentCreate

def create_new_enrollment(db: Session, payload: EnrollmentCreate):
    student = db.query(Student).filter(Student.id == payload.student_id).first()
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sinh viên không tồn tại.")
    
    if student.status != "ACTIVE":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Sinh viên không ở trạng thái ACTIVE.")

    course = db.query(Course).filter(Course.id == payload.course_id).first()
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Khóa học không tồn tại.")

    if course.status != "OPEN":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Khóa học đã đóng (CLOSED).")

    existing_enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == payload.student_id,
        Enrollment.course_id == payload.course_id
    ).first()
    if existing_enrollment:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Sinh viên đã đăng ký khóa học này từ trước.")

    new_enrollment = Enrollment(student_id=payload.student_id, course_id=payload.course_id)
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)
    return new_enrollment
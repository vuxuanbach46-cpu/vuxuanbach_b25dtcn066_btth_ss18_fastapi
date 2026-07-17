from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import schemas.student as schemas
import services.student as services

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/{student_id}", response_model=schemas.StudentDetailResponse)
def get_student_by_id(student_id: int, db: Session = Depends(get_db)):
    return services.get_student_detail(db, student_id)
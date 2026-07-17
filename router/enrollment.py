from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
import schemas.enrollment as schemas
import services.enrollment as services

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("/", response_model=schemas.EnrollmentResponse, status_code=status.HTTP_201_CREATED)
def enroll_course(payload: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    return services.create_new_enrollment(db, payload)
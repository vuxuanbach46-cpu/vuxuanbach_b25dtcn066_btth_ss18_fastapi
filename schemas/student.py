from pydantic import BaseModel
from typing import List

class DepartmentInfo(BaseModel):
    id: int
    name: str
    class Config:
        from_attributes = True

class CourseInfo(BaseModel):
    id: int
    name: str
    status: str
    class Config:
        from_attributes = True

class StudentDetailResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentInfo
    courses: List[CourseInfo]

    class Config:
        from_attributes = True
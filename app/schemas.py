from pydantic import BaseModel, EmailStr

class CreateStudent(BaseModel):
    id : int
    full_name: str
    email : EmailStr

class CreateCourse(BaseModel):
    id : int
    name: str

class Enrollment(BaseModel):
    id : int 
    student_id: int
    course_id : int




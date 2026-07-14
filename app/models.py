from database import Base
from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship

Enrollment = Table(
    "enrollment",
    Base.metadata,
    Column("id", Integer, primary_key= True),
    Column("student_id", Integer, ForeignKey("students.id")),
    Column("course_id", Integer, ForeignKey("courses.id"))
)

class StudentModel(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    full_name = Column(String(100))
    email = Column(String(100))

    courses = relationship("CourseModel", secondary= Enrollment , back_populates= "students")
class CourseModel(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key= True)
    name = Column(String(100))

    students = relationship("StudentModel", secondary= Enrollment, back_populates= "courses")


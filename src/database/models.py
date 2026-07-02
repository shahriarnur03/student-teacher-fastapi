from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    role = Column(String, nullable=False)
    
    teaching_courses = relationship("Course", back_populates="teacher")
    
class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    note = Column(String, nullable= True)
    
    teacher = relationship("User", back_populates="teaching_courses")
    students = relationship("CourseStudent", back_populates= "course")
    lessons = relationship("Lesson", back_populates= "course")

class CourseStudent(Base):
    __tablename__ = "course_studnet"
    
    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    course = relationship("Course", back_populates="student")
    student = relationship("User")
    
    __table_args__ = (
        UniqueConstraint("course_id", "student_id", name="unique_course_student")
    )
    
class Lesson(Base):
    __tablename__ = "lessons"
    
    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    course = relationship("Course", back_populates="lessons")
    
    
    
    
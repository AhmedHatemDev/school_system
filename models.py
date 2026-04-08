from database import Base ,create_db,engine
from sqlalchemy import Column , Integer , String , Table , ForeignKey
from sqlalchemy.orm import relationship
from uuid import uuid4

associated = Table(
    'associated',
    Base.metadata,
    Column('courses_id',ForeignKey('courses.id'),primary_key=True),
    Column('students_id',ForeignKey('students.id'),primary_key=True)
)

class Student(Base):
    __tablename__ = 'students'
    id = Column(String,primary_key=True,default=lambda:str(uuid4()))
    name = Column(String,nullable=False,unique=True)
    courses = relationship('Course',back_populates='students',secondary=associated)

class Course(Base):
    __tablename__ = 'courses'
    id = Column(String,primary_key=True,default=lambda:str(uuid4()))
    name =Column(String,nullable=False)
    students = relationship('Student',back_populates='courses',secondary=associated)
    teacher_id = Column(ForeignKey('teacher.id'))
    teacher = relationship('Teacher',back_populates='courses')

class Teacher(Base):
    __tablename__ = 'teacher'
    id = Column(String,primary_key=True,default=lambda:str(uuid4()))
    name = Column(String,nullable=False)
    courses = relationship('Course',back_populates='teacher')

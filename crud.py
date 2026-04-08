from models import Student , Course , associated , Teacher
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select , insert 
from sqlalchemy.orm import selectinload

async def get_all_users(db:AsyncSession):
    users = await db.execute(select(Student).options(selectinload(Student.courses)))
    users = users.scalars().all()
    return users

async def get_all_courses(db:AsyncSession):
    courses = await db.execute(select(Course).options(selectinload(Course.students)))
    courses = courses.scalars().all()
    return courses

async def make_user(db:AsyncSession,username:str):
    try:
        new_user = Student(name=username)
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)
    except:
        return None
    return new_user

async def make_course(db:AsyncSession,course_name:str):
    new_course = Course(name=course_name)
    db.add(new_course)
    await db.commit()
    await db.refresh(new_course)
    return new_course

async def add_course_to_user(db:AsyncSession,username:str,coursename:str,):
    user = await db.execute(select(Student).options(selectinload(Student.courses)).where(Student.name == username))
    user = user.scalar_one_or_none()
    course = await db.execute(select(Course).where(Course.name == coursename))
    course = course.scalar_one_or_none()
    if not user or not course:
        return None
    user.courses.append(course)
    await db.commit()
    return coursename

async def create_teacher(db:AsyncSession,name):
    teacher = Teacher(name=name)
    db.add(teacher)
    await db.commit()
    await db.refresh(teacher)
    return teacher

async def add_course_to_teacher(teacher_name:str,course_name:str,db:AsyncSession):
    new_teacher = await db.execute(select(Teacher).options(selectinload(Teacher.courses)).where(Teacher.name == teacher_name))
    new_teacher = new_teacher.scalar_one_or_none()
    course = await db.execute(select(Course).where(Course.name == course_name))
    course = course.scalar_one_or_none()
    if not course or not new_teacher:
        return None
    new_teacher.courses.append(course)
    await db.commit()
    await db.refresh(new_teacher)
    return new_teacher
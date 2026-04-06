from database import session 
from models import Student , Course
from sqlalchemy.ext.asyncio import AsyncSession

async def make_user(db:AsyncSession,username:str):
    new_user = Student(name=username)
    await db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user

async def add_course(db:AsyncSession,course_name:str):
    new_course = Course(name=course_name)
    await db.add(new_course)
    await db.commit()
    await db.refresh(new_course)
    return new_course
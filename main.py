from fastapi import FastAPI , Depends , HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from crud import *
from database import create_db , get_session
from schema import *
async def lifespan(app:FastAPI):
    await create_db()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/get_all_users",response_model=list[Userout])
async def get_users(db:AsyncSession=Depends(get_session)):
    users = await get_all_users(db=db)
    return users

@app.get("/get_all_courses",response_model=list[courseout])
async def get_courses(db:AsyncSession=Depends(get_session)):
    courses = await get_all_courses(db=db)
    return courses  

@app.post("/create_user",response_model=Userout)
async def create_user(new_user:User,db:AsyncSession=Depends(get_session)):
    user = await make_user(db=db,username=new_user.name)
    if user :
        return user
    raise HTTPException(status_code=500,detail='username already exists please choose antohter name')

@app.post("/add_course",response_model=courseout)
async def add_course(new_course:course,db:AsyncSession=Depends(get_session)):
    course = await make_course(db=db,course_name=new_course.name)
    if course:
        return course
    raise HTTPException(status_code=404,detail='course exists')

@app.post("/add_course_to_user",response_model=Userout)
async def add_course_to_student(
    user:User,
    course:course,
    db:AsyncSession=Depends(get_session)):

    course = await add_course_to_user(db=db,username=user.name,coursename=course.name)
    if course:
        return {"course added succefully":course.name}
    raise HTTPException(status_code=404,detail="either user or course does not exists")

@app.post("/create_teacher")
async def add_teacher(teacher:teachercreate,db:AsyncSession=Depends(get_session)):
    await create_teacher(db=db,name=teacher.name)
    return teacher

@app.post("/add_course_to_T")
async def add_course_to_Teacher(teacher:str,courses:str,db:AsyncSession=Depends(get_session)):
    new_teacher = await add_course_to_teacher(teacher_name=teacher,course_name=courses,db=db)
    if new_teacher:
        return new_teacher
    raise HTTPException(status_code=404,detail='teacher not found')
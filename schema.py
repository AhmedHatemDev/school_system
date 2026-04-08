from pydantic import BaseModel

class User(BaseModel):
    name:str
    class Config:
        from_attributes=True

class course(BaseModel):
    name:str
    class Config:from_attributes=True

class Usercourseout(BaseModel):
    name:str
    class Config:from_attributes=True

class teachercreate(BaseModel):
    name:str
    class Config:
        from_attributes=True

class teacherout(BaseModel):
    name:str
    courses:list[course]
    class Config:
        from_attributes=True

class courseout(BaseModel):
    name:str
    students:list[User] | None
    class Config:from_attributes=True

class Userout(BaseModel):
    name:str
    courses:list[Usercourseout] | None
    class Config:from_attributes=True

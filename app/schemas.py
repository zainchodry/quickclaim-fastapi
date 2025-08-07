from pydantic import BaseModel, EmailStr
from app.models import *
from datetime import date
from typing import List



class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str




class UserOut(BaseModel):
    id:int
    username:str
    email:EmailStr

    class Config:
        orm_mode = True





class Token(BaseModel):
    access_token:str
    token_type:str =  "bearer"




class GoalCreate(BaseModel):
    title: str
    total_tasks: int
    deadline: date

class TaskOut(BaseModel):
    id: int
    title: str
    due_date: date
    is_done: bool
    class Config:
        orm_mode = True

class GoalOut(BaseModel):
    id: int
    title: str
    deadline: date
    total_tasks: int
    tasks: List[TaskOut]
    class Config:
        orm_mode = True



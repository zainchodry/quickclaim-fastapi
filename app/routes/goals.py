from sqlalchemy.orm import Session
from app.database import *
from fastapi import APIRouter, Depends, HTTPException, status
from app.models import *
from app.schemas import *
from app import models 
from app.utils.jwt_handler import *



router = APIRouter(prefix="/goals", tags=["Goals"])
@router.post("/", response_model=GoalOut)
def create_goal(goal:GoalCreate, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    goalcreate = models.Goal(**goal.dict(), owner_id = current_user.id)
    db.add(goalcreate)
    db.commit()
    db.refresh(goalcreate)
    return goalcreate



@router.get("/", response_model=list[GoalOut])
def get_goal(db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    getgoal = db.query(models.Goal).filter(models.Goal.owner_id == current_user.id).all()
    return getgoal



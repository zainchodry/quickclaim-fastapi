from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import *
from app.utils.jwt_handler import *
from app import models, schemas, auth
from datetime import date

router = APIRouter(prefix="/tasks", tags=["Tasks"])




@router.post("/auto/{goal_id}")
def auto_create(goal_id: int, db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    goal = db.query(models.Goal).filter_by(id=goal_id, owner_id=user.id).first()
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    due_dates = auth.generate_dates(date.today(), goal.deadline, goal.total_tasks)
    for i, due in enumerate(due_dates):
        task = models.Task(goal_id=goal.id, title=f"Task {i+1}", due_date=due)
        db.add(task)
    db.commit()
    return {"msg": "Tasks auto-created"}




@router.post("/{task_id}/complete")
def complete_task(task_id: int, db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    task = db.query(models.Task).join(models.Goal).filter(models.Task.id == task_id, models.Goal.owner_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.is_done = True
    db.commit()
    return {"msg": "Task marked as completed"}



@router.get("/today", response_model=list[schemas.TaskOut])
def today_tasks(db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    today = date.today()
    return db.query(models.Task).join(models.Goal).filter(
        models.Goal.owner_id == user.id,
        models.Task.due_date == today
    ).all()



@router.get("/summary")
def summary(db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    total = db.query(models.Task).join(models.Goal).filter(models.Goal.owner_id == user.id).count()
    done = db.query(models.Task).join(models.Goal).filter(models.Goal.owner_id == user.id, models.Task.is_done == True).count()
    return {"total_tasks": total, "completed": done, "pending": total - done}

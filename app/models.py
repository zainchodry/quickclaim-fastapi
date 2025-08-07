from sqlalchemy import Column, Integer, String, Float, ForeignKey,Date, Boolean
from app.database import Base
from sqlalchemy.orm import relationship



class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, nullable = False)
    email = Column(String, nullable = False, unique=True)
    password = Column(String, nullable = False)

    goals = relationship("Goal", back_populates="owner")


    def __repr__(self):
        return self.username
    


class Goal(Base):
    __tablename__ = "goals"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    total_tasks = Column(Integer)
    deadline = Column(Date)
    owner_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="goals")
    tasks = relationship("Task", back_populates="goal")



class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True)
    goal_id = Column(Integer, ForeignKey("goals.id"))
    title = Column(String)
    due_date = Column(Date)
    is_done = Column(Boolean, default=False)

    goal = relationship("Goal", back_populates="tasks")




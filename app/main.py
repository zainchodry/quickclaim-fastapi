from fastapi import FastAPI
from app.routes import users,tasks,goals
from app.database import Base, engine

app = FastAPI()
Base.metadata.create_all(engine)


app.include_router(users.router)
app.include_router(goals.router)
app.include_router(tasks.router)

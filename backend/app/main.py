from fastapi import FastAPI
from app.api import auth, projects, tasks, users, messages

app = FastAPI(title="SynergySphere API")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(projects.router, prefix="/projects", tags=["Projects"])
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
app.include_router(messages.router, prefix="/messages", tags=["Messages"])

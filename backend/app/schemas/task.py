# app/schemas/task.py
from pydantic import BaseModel
from typing import Optional
from datetime import date


# -----------------------------
# For creating a task
# -----------------------------
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    assignee_id: Optional[int] = None
    due_date: Optional[date] = None
    status: Optional[str] = "todo"  # default status

    class Config:
        orm_mode = True


# -----------------------------
# For updating a task
# -----------------------------
class TaskUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    assignee_id: Optional[int]
    due_date: Optional[date]
    status: Optional[str]

    class Config:
        orm_mode = True


# -----------------------------
# For returning task info
# -----------------------------
class TaskOut(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    assignee_id: Optional[int]
    due_date: Optional[date] = None
    status: str
    project_id: int

    class Config:
        orm_mode = True

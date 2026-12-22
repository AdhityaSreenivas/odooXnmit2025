# app/schemas/task.py
from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict

from app.models.task import TaskStatus


class TaskCreate(BaseModel):
    """Body for POST /projects/{project_id}/tasks."""

    title: str
    description: Optional[str] = None
    assignee_id: Optional[int] = None
    due_date: Optional[date] = None
    status: TaskStatus = TaskStatus.TODO  # "To-Do", "In Progress" or "Done"


class TaskUpdate(BaseModel):
    """Body for PUT /tasks/{task_id}. Send only the fields to change."""

    title: Optional[str] = None
    description: Optional[str] = None
    assignee_id: Optional[int] = None
    due_date: Optional[date] = None
    status: Optional[TaskStatus] = None


class TaskOut(BaseModel):
    """Task as returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str] = None
    assignee_id: Optional[int] = None
    due_date: Optional[date] = None
    status: TaskStatus
    project_id: int

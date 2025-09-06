from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from enum import Enum

class TaskStatus(str, Enum):
    TODO = "To-Do"
    IN_PROGRESS = "In Progress"
    DONE = "Done"

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    status: TaskStatus = TaskStatus.TODO

class TaskCreate(TaskBase):
    assignee_id: int

class TaskOut(TaskBase):
    id: int
    project_id: int
    assignee_id: int

    class Config:
        from_attributes = True

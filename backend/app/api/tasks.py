# app/api/tasks.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from app import models, schemas
from app.core.database import get_db
from app.core.security import get_current_user

router = APIRouter()


# -----------------------------
# Create a new task
# -----------------------------
@router.post("/projects/{project_id}/tasks", response_model=schemas.TaskOut)
def create_task(
    project_id: int,
    task: schemas.TaskCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    new_task = models.Task(
        title=task.title,
        description=task.description,
        assignee_id=task.assignee_id,
        due_date=task.due_date,
        status=task.status,
        project_id=project_id,
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


# -----------------------------
# Get all tasks for a project
# -----------------------------
@router.get("/projects/{project_id}/tasks", response_model=List[schemas.TaskOut])
def get_project_tasks(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    tasks = db.query(models.Task).filter(models.Task.project_id == project_id).all()
    return tasks


# -----------------------------
# Get task details
# -----------------------------
@router.get("/tasks/{task_id}", response_model=dict)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    # Simple on-the-fly dictionary
    task_detail = {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "assignee": {"id": task.assignee.id, "name": task.assignee.name} if task.assignee else None,
        "status": task.status.value if task.status else None,
        "comments": [{"id": c.id, "content": c.content, "user_id": c.user_id} for c in task.comments],
        "due_date": task.due_date,
    }
    return task_detail


# -----------------------------
# Update a task
# -----------------------------
@router.put("/tasks/{task_id}", response_model=schemas.TaskOut)
def update_task(
    task_id: int,
    task_update: schemas.TaskUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    for key, value in task_update.dict(exclude_unset=True).items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)
    return task


# -----------------------------
# Delete a task
# -----------------------------
@router.delete("/tasks/{task_id}", response_model=dict)
def delete_task(task_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()
    return {"detail": "Task deleted successfully"}

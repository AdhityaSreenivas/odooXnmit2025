# app/api/projects.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas
from app.core.database import get_db
from app.core.security import get_current_user

router = APIRouter()

# 1. POST /projects
@router.post("/", response_model=schemas.ProjectOut)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    new_project = models.Project(
        name=project.name,
        description=project.description
    )
    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    # Add creator as admin member
    membership = models.ProjectMembership(
        user_id=current_user.id,
        project_id=new_project.id,
        role="admin"
    )
    db.add(membership)
    db.commit()

    return new_project


# 2. GET /projects
@router.get("/", response_model=List[schemas.ProjectOut])
def get_projects(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    memberships = db.query(models.ProjectMembership).filter(models.ProjectMembership.user_id == current_user.id).all()
    projects = [db.query(models.Project).get(m.project_id) for m in memberships]
    return projects


# 3. GET /projects/{project_id} -> return dict with members and tasks
@router.get("/{project_id}")
def get_project(project_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    project = db.query(models.Project).get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    membership = db.query(models.ProjectMembership).filter_by(user_id=current_user.id, project_id=project_id).first()
    if not membership:
        raise HTTPException(status_code=403, detail="Not a project member")

    members = [
        {"id": m.user.id, "name": m.user.name, "email": m.user.email, "role": m.role}
        for m in project.members
    ]

    tasks = [
        {"id": t.id, "title": t.title, "description": t.description, "assignee_id": t.assignee_id}
        for t in project.tasks
    ]

    return {
        "id": project.id,
        "name": project.name,
        "description": project.description,
        "members": members,
        "tasks": tasks
    }


# 4. PUT /projects/{project_id}
@router.put("/{project_id}", response_model=schemas.ProjectOut)
def update_project(project_id: int, project_data: schemas.ProjectUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    project = db.query(models.Project).get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    membership = db.query(models.ProjectMembership).filter_by(user_id=current_user.id, project_id=project_id).first()
    if not membership or membership.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to update project")

    project.name = project_data.name or project.name
    project.description = project_data.description or project.description

    db.commit()
    db.refresh(project)
    return project


# 5. DELETE /projects/{project_id}
@router.delete("/{project_id}", status_code=204)
def delete_project(project_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    project = db.query(models.Project).get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    membership = db.query(models.ProjectMembership).filter_by(user_id=current_user.id, project_id=project_id).first()
    if not membership or membership.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to delete project")

    db.delete(project)
    db.commit()
    return {"detail": "Project deleted successfully"}


# 6. POST /projects/{project_id}/members
@router.post("/{project_id}/members")
def add_member(project_id: int, membership_data: schemas.ProjectMembershipCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    membership = db.query(models.ProjectMembership).filter_by(user_id=current_user.id, project_id=project_id).first()
    if not membership or membership.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    new_member = models.ProjectMembership(
        user_id=membership_data.user_id,
        project_id=project_id,
        role=membership_data.role
    )
    db.add(new_member)
    db.commit()
    db.refresh(new_member)
    return {"user_id": new_member.user_id, "project_id": new_member.project_id, "role": new_member.role}


# 7. DELETE /projects/{project_id}/members/{user_id}
@router.delete("/{project_id}/members/{user_id}")
def remove_member(project_id: int, user_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    membership = db.query(models.ProjectMembership).filter_by(user_id=current_user.id, project_id=project_id).first()
    if not membership or membership.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    member = db.query(models.ProjectMembership).filter_by(project_id=project_id, user_id=user_id).first()
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    db.delete(member)
    db.commit()
    return {"detail": "Member removed successfully"}

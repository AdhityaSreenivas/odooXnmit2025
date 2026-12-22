# app/schemas/project.py
from pydantic import BaseModel, ConfigDict
from typing import Optional, List

# -------------------------
# Project Schemas
# -------------------------

class ProjectCreate(BaseModel):
    name: str
    description: str

class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class ProjectOut(BaseModel):
    id: int
    name: str
    description: str

    model_config = ConfigDict(from_attributes=True)

# -------------------------
# Project Membership Schemas
# -------------------------

class ProjectMembershipCreate(BaseModel):
    user_id: int
    role: Optional[str] = "member"

class ProjectMembershipOut(BaseModel):
    id: int
    user_id: int
    project_id: int
    role: str

    model_config = ConfigDict(from_attributes=True)

# -------------------------
# Project Detail Schema (On-the-fly dictionary version)
# -------------------------
class ProjectDetailOut(BaseModel):
    id: int
    name: str
    description: str
    members: List[ProjectMembershipOut] = []
    tasks: List[dict] = []  # simple dictionary for tasks if you haven't defined TaskOut yet

    model_config = ConfigDict(from_attributes=True)

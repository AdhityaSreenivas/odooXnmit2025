# app/schemas/comment.py
from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime


# -----------------------------
# For creating a comment
# -----------------------------
class CommentCreate(BaseModel):
    content: str

    model_config = ConfigDict(from_attributes=True)


# -----------------------------
# For updating a comment
# -----------------------------
class CommentUpdate(BaseModel):
    content: str

    model_config = ConfigDict(from_attributes=True)


# -----------------------------
# For returning comment info
# -----------------------------
class CommentOut(BaseModel):
    id: int
    content: str
    task_id: int
    user_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

# app/schemas/comment.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


# -----------------------------
# For creating a comment
# -----------------------------
class CommentCreate(BaseModel):
    content: str

    class Config:
        orm_mode = True


# -----------------------------
# For updating a comment
# -----------------------------
class CommentUpdate(BaseModel):
    content: str

    class Config:
        orm_mode = True


# -----------------------------
# For returning comment info
# -----------------------------
class CommentOut(BaseModel):
    id: int
    content: str
    task_id: int
    user_id: int
    created_at: datetime

    class Config:
        orm_mode = True

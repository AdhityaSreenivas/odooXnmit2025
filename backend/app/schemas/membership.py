from pydantic import BaseModel

class MembershipBase(BaseModel):
    role: str = "member"

class MembershipCreate(MembershipBase):
    user_id: int
    project_id: int

class MembershipOut(MembershipBase):
    id: int
    user_id: int
    project_id: int

    class Config:
        from_attributes = True

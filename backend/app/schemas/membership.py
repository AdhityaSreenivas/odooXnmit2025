from pydantic import BaseModel, ConfigDict

class MembershipBase(BaseModel):
    role: str = "member"

class MembershipCreate(MembershipBase):
    user_id: int
    project_id: int

class MembershipOut(MembershipBase):
    id: int
    user_id: int
    project_id: int

    model_config = ConfigDict(from_attributes=True)

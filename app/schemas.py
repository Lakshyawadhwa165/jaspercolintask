from pydantic import BaseModel, Field, validator
from typing import Optional
import uuid
from enum import Enum as PyEnum


class StatusEnum(str, PyEnum):
    pending = "pending"
    in_progress = "in-progress"
    completed = "completed"

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: StatusEnum





class TaskUpdate(BaseModel):
    title: Optional[str]
    status: Optional[str]
    @validator('status')
    def validate_status(cls, v):
        if v not in ('pending', 'in-progress', 'completed'):
            raise ValueError('Invalid status')
        return v

class TaskOut(BaseModel):
    id: uuid.UUID
    title: str
    description: Optional[str]
    status: str
    created_at: str
    updated_at: str

    class Config:
        orm_mode = True

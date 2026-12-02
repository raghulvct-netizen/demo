from pydantic import BaseModel
from datetime import date
from typing import Optional


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "pending"
    priority: str = "medium"
    due_date: Optional[date] = None


class TaskResponse(TaskCreate):
    id: int

    class Config:
        from_attributes = True
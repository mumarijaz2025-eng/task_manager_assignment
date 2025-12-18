# schemas/task.py
from uuid import UUID
from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel, Field
from models.task import TaskStatus

class TaskCreate(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10)
    due_date: date
    status: Optional[TaskStatus] = TaskStatus.PENDING

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=5, max_length=100)
    description: Optional[str] = Field(None, min_length=10)
    due_date: Optional[date] = None
    status: Optional[TaskStatus] = None

class TaskFilter(BaseModel):
    status: Optional[TaskStatus] = None
    search: Optional[str] = None

class TaskResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: str
    status: TaskStatus
    due_date: date
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class PaginatedTasksResponse(BaseModel):
    items: List[TaskResponse]
    total: int
    limit: int
    offset: int
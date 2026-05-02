from pydantic import BaseModel
from typing import Optional

class TaskCreate(BaseModel):
    title: str

class Task(BaseModel):
    id: int
    title: str
    completed: bool = False

class HealthResponse(BaseModel):
    status: str
    database: Optional[str] = None

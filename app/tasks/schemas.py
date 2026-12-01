from pydantic import BaseModel, ConfigDict, Field, model_validator
from datetime import datetime
from typing import Optional, Literal

class TaskCreate(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: Optional[Literal["todo", "in_progress", "done"]] = None
    priority: Optional[Literal["low", "medium", "high"]] = None

    @model_validator(mode='before')
    @classmethod
    def check_empty_request(cls, data):
        if not data:
            raise ValueError("Поля для обновления не переданы")
        return data

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    priority: str
    created_at: datetime
    updated_at: datetime
    owner_id: int

    model_config = ConfigDict(from_attributes=True)

class TaskListResponse(BaseModel):
    items: list[TaskResponse]
    total: int
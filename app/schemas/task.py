"""Task schemas for Celery task management."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    """Schema for creating a new task."""

    task_type: str = Field(..., description="Type of task to execute")
    params: dict[str, Any] = Field(default={}, description="Task parameters")


class TaskStatusResponse(BaseModel):
    """Schema for task status response."""

    task_id: str = Field(..., description="Unique task identifier")
    status: str = Field(..., description="Task status (pending, started, completed, failed, retrying)")
    result: dict[str, Any] | None = Field(None, description="Task result if completed")
    error: str | None = Field(None, description="Error message if failed")
    started_at: datetime | None = Field(None, description="Task start timestamp")
    completed_at: datetime | None = Field(None, description="Task completion timestamp")
    created_at: datetime = Field(..., description="Task creation timestamp")

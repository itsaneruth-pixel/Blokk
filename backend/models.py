from typing import Optional
from datetime import datetime
from sqlmodel import Field, SQLModel, Enum
import enum

class Priority(str, enum.Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class TaskBase(SQLModel):
    title: str = Field(index=True)
    priority: Priority = Field(default=Priority.MEDIUM)
    duration: int  # in minutes
    deadline: Optional[datetime] = None
    completed: bool = Field(default=False)

class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class TaskCreate(TaskBase):
    pass

class TaskUpdate(SQLModel):
    title: Optional[str] = None
    priority: Optional[Priority] = None
    duration: Optional[int] = None
    deadline: Optional[datetime] = None
    completed: Optional[bool] = None

class BlockType(str, enum.Enum):
    WORK = "Work"
    RECOVERY = "Recovery"

class ScheduledBlock(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    type: BlockType
    start_time: datetime
    end_time: datetime
    task_id: Optional[int] = Field(default=None, foreign_key="task.id")

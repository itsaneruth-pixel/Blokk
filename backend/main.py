from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime

from .database import create_db_and_tables, get_session
from .models import Task, TaskCreate, TaskUpdate, ScheduledBlock, Priority
from .scheduler import schedule_tasks

app = FastAPI(title="Blokk API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.post("/tasks/", response_model=Task)
def create_task(task: TaskCreate, session: Session = Depends(get_session)):
    db_task = Task.model_validate(task)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@app.get("/tasks/", response_model=List[Task])
def read_tasks(
    offset: int = 0,
    limit: int = Query(default=100, le=100),
    session: Session = Depends(get_session),
):
    tasks = session.exec(select(Task).offset(offset).limit(limit)).all()
    return tasks

@app.get("/tasks/{task_id}", response_model=Task)
def read_task(task_id: int, session: Session = Depends(get_session)):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.patch("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskUpdate, session: Session = Depends(get_session)):
    db_task = session.get(Task, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    task_data = task.model_dump(exclude_unset=True)
    for key, value in task_data.items():
        setattr(db_task, key, value)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, session: Session = Depends(get_session)):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    session.delete(task)
    session.commit()
    return {"ok": True}

@app.get("/schedule/", response_model=List[ScheduledBlock])
def get_schedule(session: Session = Depends(get_session)):
    tasks = session.exec(select(Task)).all()
    # For simplicity, we regenerate the schedule based on current tasks
    schedule = schedule_tasks(tasks)
    return schedule

@app.get("/analytics/")
def get_analytics(session: Session = Depends(get_session)):
    tasks = session.exec(select(Task)).all()
    total_tasks = len(tasks)
    completed_tasks = len([t for t in tasks if t.completed])
    completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0

    focus_hours = sum(t.duration for t in tasks if t.completed) / 60

    # Simple weighted Productivity Score: (Completed Tasks / Total) * (Average Priority of Completed)
    priority_weights = {Priority.HIGH: 3, Priority.MEDIUM: 2, Priority.LOW: 1}
    total_weight = sum(priority_weights.get(t.priority, 1) for t in tasks if t.completed)
    productivity_score = (total_weight / (total_tasks * 3) * 100) if total_tasks > 0 else 0

    return {
        "completion_rate": round(completion_rate, 2),
        "focus_hours": round(focus_hours, 2),
        "productivity_score": round(productivity_score, 2),
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks
    }

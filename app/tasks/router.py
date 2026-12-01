from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional, Literal
from app.database import get_db
from app.tasks.schemas import TaskCreate, TaskResponse, TaskUpdate, TaskListResponse
from app.tasks import service
from app.auth.dependencies import get_current_user
from app.users.models import User

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_new_task(task: TaskCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return service.create_task(db=db, task=task, owner_id=current_user.id)

@router.get("/", response_model=TaskListResponse)
def read_tasks(
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user),
    status: Optional[Literal["todo", "in_progress", "done"]] = Query(None),
    priority: Optional[Literal["low", "medium", "high"]] = Query(None),
    search: Optional[str] = Query(None),
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    total, tasks = service.get_tasks(db=db, owner_id=current_user.id, status=status, priority=priority, search=search, limit=limit, offset=offset)
    return {"items": tasks, "total": total}

@router.get("/{task_id}", response_model=TaskResponse)
def read_task(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = service.get_task(db=db, task_id=task_id, owner_id=current_user.id)
    if not task: raise HTTPException(status_code=404, detail="Задача не найдена")
    return task

@router.patch("/{task_id}", response_model=TaskResponse)
def update_existing_task(task_id: int, task_update: TaskUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = service.get_task(db=db, task_id=task_id, owner_id=current_user.id)
    if not task: raise HTTPException(status_code=404, detail="Задача не найдена")
    return service.update_task(db=db, task=task, update_data=task_update.model_dump(exclude_unset=True))

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_task(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = service.get_task(db=db, task_id=task_id, owner_id=current_user.id)
    if not task: raise HTTPException(status_code=404, detail="Задача не найдена")
    service.delete_task(db=db, task=task)
    return None
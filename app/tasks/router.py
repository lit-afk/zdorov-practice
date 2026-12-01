from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.tasks.schemas import TaskCreate, TaskResponse, TaskUpdate
from app.tasks import service
from app.auth.dependencies import get_current_user
from app.users.models import User

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_new_task(
    task: TaskCreate, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    return service.create_task(db=db, task=task, owner_id=current_user.id)

@router.get("/", response_model=List[TaskResponse])
def read_tasks(
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    return service.get_tasks(db=db, owner_id=current_user.id)

@router.get("/{task_id}", response_model=TaskResponse)
def read_task(
    task_id: int, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    task = service.get_task(db=db, task_id=task_id, owner_id=current_user.id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Задача не найдена"
        )
    return task

@router.patch("/{task_id}", response_model=TaskResponse)
def update_existing_task(
    task_id: int, 
    task_update: TaskUpdate, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    task = service.get_task(db=db, task_id=task_id, owner_id=current_user.id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Задача не найдена"
        )
    
    return service.update_task(db=db, task=task, update_data=task_update.model_dump(exclude_unset=True))

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_task(
    task_id: int, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    task = service.get_task(db=db, task_id=task_id, owner_id=current_user.id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Задача не найдена"
        )
    
    service.delete_task(db=db, task=task)
    return None
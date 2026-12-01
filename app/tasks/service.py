from sqlalchemy.orm import Session
from app.tasks.models import Task
from app.tasks.schemas import TaskCreate

def create_task(db: Session, task: TaskCreate, owner_id: int):
    # Сервер сам назначает владельца (owner_id)
    db_task = Task(
        title=task.title,
        description=task.description,
        owner_id=owner_id 
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_tasks(db: Session, owner_id: int):
    return db.query(Task).filter(Task.owner_id == owner_id).all()

def get_task(db: Session, task_id: int, owner_id: int):
    return db.query(Task).filter(Task.id == task_id, Task.owner_id == owner_id).first()

def update_task(db: Session, task: Task, update_data: dict):
    for key, value in update_data.items():
        setattr(task, key, value)
    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task: Task):
    db.delete(task)
    db.commit()
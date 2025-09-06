from sqlalchemy.orm import Session
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from typing import List, Optional

class TaskRepository:
    
    @staticmethod
    def get_tasks_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Task]:
        return db.query(Task).filter(Task.owner_id == user_id).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_task_by_id(db: Session, task_id: int, user_id: int) -> Optional[Task]:
        return db.query(Task).filter(Task.id == task_id, Task.owner_id == user_id).first()
    
    @staticmethod
    def create_task(db: Session, task: TaskCreate, user_id: int) -> Task:
        db_task = Task(
            title=task.title,
            description=task.description,
            category=task.category,
            owner_id=user_id
        )
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        return db_task
    
    @staticmethod
    def update_task(db: Session, task_id: int, task_update: TaskUpdate, user_id: int) -> Optional[Task]:
        db_task = db.query(Task).filter(Task.id == task_id, Task.owner_id == user_id).first()
        if db_task:
            update_data = task_update.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_task, field, value)
            db.commit()
            db.refresh(db_task)
            return db_task
        return None
    
    @staticmethod
    def delete_task(db: Session, task_id: int, user_id: int) -> bool:
        db_task = db.query(Task).filter(Task.id == task_id, Task.owner_id == user_id).first()
        if db_task:
            db.delete(db_task)
            db.commit()
            return True
        return False
    
    @staticmethod
    def get_tasks_by_status(db: Session, user_id: int, is_completed: bool) -> List[Task]:
        return db.query(Task).filter(
            Task.owner_id == user_id, 
            Task.is_completed == is_completed
        ).all()
    
    @staticmethod
    def get_tasks_by_category(db: Session, user_id: int, category: str) -> List[Task]:
        return db.query(Task).filter(
            Task.owner_id == user_id, 
            Task.category == category
        ).all()
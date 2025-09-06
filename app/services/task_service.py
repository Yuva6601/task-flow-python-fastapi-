from sqlalchemy.orm import Session
from app.repositories.task_repo import TaskRepository
from app.schemas.task import TaskCreate, TaskUpdate
from app.models.task import Task
from typing import List, Optional

class TaskService:
    
    @staticmethod
    def get_user_tasks(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Task]:
        return TaskRepository.get_tasks_by_user(db, user_id, skip, limit)
    
    @staticmethod
    def get_task(db: Session, task_id: int, user_id: int) -> Optional[Task]:
        return TaskRepository.get_task_by_id(db, task_id, user_id)
    
    @staticmethod
    def create_task(db: Session, task: TaskCreate, user_id: int) -> Task:
        return TaskRepository.create_task(db, task, user_id)
    
    @staticmethod
    def update_task(db: Session, task_id: int, task_update: TaskUpdate, user_id: int) -> Optional[Task]:
        return TaskRepository.update_task(db, task_id, task_update, user_id)
    
    @staticmethod
    def delete_task(db: Session, task_id: int, user_id: int) -> bool:
        return TaskRepository.delete_task(db, task_id, user_id)
    
    @staticmethod
    def get_completed_tasks(db: Session, user_id: int) -> List[Task]:
        return TaskRepository.get_tasks_by_status(db, user_id, True)
    
    @staticmethod
    def get_pending_tasks(db: Session, user_id: int) -> List[Task]:
        return TaskRepository.get_tasks_by_status(db, user_id, False)
    
    @staticmethod
    def get_tasks_by_category(db: Session, user_id: int, category: str) -> List[Task]:
        return TaskRepository.get_tasks_by_category(db, user_id, category)
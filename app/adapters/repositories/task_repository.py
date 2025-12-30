from app.base import Base
from app.domain.task import Task
from app.domain.task import TaskStatus
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, func, Enum as SAEnum
from sqlalchemy.orm import sessionmaker, Mapped, mapped_column
from typing import Dict, List, Optional

class TaskModel(Base):
    __tablename__ = "tasks"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(String)
    status: Mapped[TaskStatus] = mapped_column(SAEnum(TaskStatus), default=TaskStatus.pending)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

class TaskRepository:
    def __init__(self, session_factory: sessionmaker): 
        self._sf = session_factory

    def add(self, data: Dict) -> Task:
        with self._sf() as s:
            obj = TaskModel(**data)
            s.add(obj); s.commit(); s.refresh(obj)
            return Task(id=obj.id, title=obj.title, description=obj.description, status=obj.status, created_at=obj.created_at)  
    
    def get(self, task_id: int) -> Optional[Task]:
        with self._sf() as s:
            r = s.get(TaskModel, task_id)
            return None if not r else Task(id=r.id, title=r.title, description=r.description, status=r.status, created_at=r.created_at)
        
    def list(self) -> List[Task]:
        with self._sf() as s:
            return [Task(id=r.id, title=r.title, description=r.description, status=r.status, created_at=r.created_at) for r in s.query(TaskModel).all()]

    def update(self, task_id: int, data: Dict) -> Optional[Task]:
        with self._sf() as s:
            r = s.get(TaskModel, task_id)
            if not r: return None
            for k, v in data.items(): setattr(r, k, v)
            s.commit(); s.refresh(r)
            return Task(id=r.id, title=r.title, description=r.description, status=r.status, created_at=r.created_at)

    def delete(self, task_id: int) -> bool:
        with self._sf() as s:
            r = s.get(TaskModel, task_id)
            if not r: return False
            s.delete(r); s.commit(); return True
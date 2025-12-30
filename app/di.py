from app.adapters.repositories.task_repository import TaskRepository
from app.use_cases.task_usecases import TaskUseCases
from app.db import SessionLocal

_task_repository = TaskRepository(SessionLocal)
_task_usecases = TaskUseCases(_task_repository)

def get_task_usecases():
    return _task_usecases
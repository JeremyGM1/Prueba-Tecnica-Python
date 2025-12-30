from app.adapters.auth_dependency import get_current_user
from app.di import get_task_usecases
from app.use_cases.task_usecases import TaskUseCases
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List, Literal

router = APIRouter(prefix="/tasks", tags=["tasks"])

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: Literal["pending", "in_progress", "done"] = "pending"

class TaskOut(TaskCreate):
    id: int

@router.post("/", response_model = TaskOut, status_code = 201)
def create_task(payload: TaskCreate, usecases = Depends(get_task_usecases), user=Depends(get_current_user)):
    task = usecases.create_task(payload.model_dump())
    return task

@router.get("/", response_model = List[TaskOut], status_code = 200)
def list_tasks(usecases: TaskUseCases = Depends(get_task_usecases), user=Depends(get_current_user)):
    return usecases.list_tasks()

@router.get("/{task_id}", response_model = TaskOut, status_code = 200)
def get_task(task_id: int, usecases: TaskUseCases = Depends(get_task_usecases), user=Depends(get_current_user)):
    task = usecases.get_task(task_id)
    if not task:
        raise HTTPException(status_code = 404, detail="Task not found")
    return task

@router.put("/{task_id}", status_code = 204)
def update_task(task_id: int, payload: TaskCreate, usecases: TaskUseCases = Depends(get_task_usecases), user=Depends(get_current_user)):
    task = usecases.update_task(task_id, payload.model_dump())
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.delete("/{task_id}", status_code = 204)
def delete_task(task_id: int, usecases: TaskUseCases = Depends(get_task_usecases), user=Depends(get_current_user)):
    ok = usecases.delete_task(task_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
    return
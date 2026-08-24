from typing import Annotated

from fastapi import APIRouter, Depends

from app.dependencies import get_task_service
from app.services.task_service import TaskService
from app.schemas.task import TaskCreate
from app.models import Task


router = APIRouter(prefix="/tasks", tags=["Tasks"])


TaskServiceDependency = Annotated[
    TaskService,
    Depends(get_task_service),
]


@router.get("/")
async def read_tasks(service: TaskServiceDependency):
    return await service.get_tasks()

@router.post("/")
async def create_task (task_data: TaskCreate, service: TaskServiceDependency):
    task = Task (
        title = task_data.title,
        completed = False
    )

    return await service.create_task (task)
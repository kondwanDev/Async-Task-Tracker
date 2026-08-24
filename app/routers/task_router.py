from typing import Annotated

from fastapi import APIRouter, Depends

from app.dependencies import get_task_service
from app.services.task_service import TaskService


router = APIRouter(prefix="/tasks", tags=["Tasks"])


TaskServiceDependency = Annotated[
    TaskService,
    Depends(get_task_service),
]


@router.get("/")
async def read_tasks(service: TaskServiceDependency):
    return await service.get_tasks()
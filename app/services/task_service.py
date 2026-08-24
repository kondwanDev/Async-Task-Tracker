from app.repositories.task_repository import TaskRepository
from app.models import Task


class TaskService:
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    async def get_tasks(self):
        return await self.repository.get_all_tasks()

    async def create_task(self, task: Task) -> Task:
       return await self.repository.create_task(task)
from app.repositories.task_repository import TaskRepository


class TaskService:
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    async def get_tasks(self):
        return await self.repository.get_all_tasks()
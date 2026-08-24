from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Task


class TaskRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_tasks(self) -> list[Task]:
        statement = select(Task)

        result = await self.session.execute(statement)

        return result.scalars().all()
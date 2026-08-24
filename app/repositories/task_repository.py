from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Task


class TaskRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_tasks(self) -> list[Task]:
        statement = select(Task) # sql to be executed

        result = await self.session.execute(statement) # sql executed

        return result.scalars().all()

    async def create_task (self, task: Task) -> Task:
        self.session.add (task) # sqlarchmy I want this object to be inserted into the database

        await self.session.commit() # Commit the current transaction.

        await self.session.refresh(task) # makes sure Python object reflects the database's current values.

        return task
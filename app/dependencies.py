from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import session_factory
from app.repositories.task_repository import TaskRepository
from app.services.task_service import TaskService


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with session_factory() as session:
        yield session


async def get_task_service(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> TaskService:
    repository = TaskRepository(session)
    return TaskService(repository)
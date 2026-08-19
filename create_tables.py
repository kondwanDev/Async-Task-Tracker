import asyncio

from app.database import engine
from app.models import Base, Task


async def create_tables():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)


asyncio.run(create_tables())
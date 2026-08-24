import asyncio

from sqlalchemy import select

from app.database import session_factory
from app.models import Task


async def test_flush_and_rollback():
    async with session_factory() as session:

        task = Task(
            title="This task will be rolled back"
        )
    
        session.add(task) # Add the task to the session

        print("Before flush:")
        print("Task ID:", task.id)

        await session.flush()

        print("\nAfter flush:")
        print("Task ID:", task.id)

        await session.rollback()

        print("\nAfter rollback:")
        print("Task was rolled back.")


asyncio.run(test_flush_and_rollback()) # Run the test function
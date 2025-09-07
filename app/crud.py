from sqlalchemy.future import select
from app.models import Task
from uuid import UUID

async def create_task(session, task_data):
    new_task = Task(**task_data)
    session.add(new_task)
    await session.commit()
    await session.refresh(new_task)
    return new_task

async def get_tasks(session, skip: int, limit: int):
    result = await session.execute(select(Task).offset(skip).limit(limit))
    return result.scalars().all()

async def get_task(session, id: UUID):
    result = await session.execute(select(Task).where(Task.id == id))
    return result.scalar_one_or_none()

async def update_task(session, id: UUID, updates):
    task = await get_task(session, id)
    if task:
        for key, value in updates.items():
            setattr(task, key, value)
        await session.commit()
        await session.refresh(task)
    return task

async def delete_task(session, id: UUID):
    task = await get_task(session, id)
    if task:
        await session.delete(task)
        await session.commit()
    return task

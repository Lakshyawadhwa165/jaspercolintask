from fastapi import FastAPI, Depends, HTTPException, Query
from app.database import get_session
from app.schemas import TaskCreate, TaskUpdate, TaskOut
from app.crud import create_task, get_tasks, update_task, delete_task
from app.health import router as health_router
from app.auth import create_token,verify_token
import json
from  app.redis import redis

app = FastAPI()
app.include_router(health_router)
CACHE_EXPIRE = 300 


@app.get("/token")
async def get_token(user: str = Query(..., description="User ID or username")):
     
     token = create_token({"sub": user})
     return {"access_token": token}


@app.post("/tasks/", response_model=TaskOut)
async def create_task_api(
    task: TaskCreate,
    session=Depends(get_session),
    token_payload=Depends(verify_token)
):
    created_task = await create_task(session, task.dict())
    cache_key = f"task:{created_task.id}"
    await redis.set(cache_key, json.dumps(created_task.__dict__), ex=CACHE_EXPIRE)
    return created_task

@app.get("/tasks/", response_model=list[TaskOut])
async def get_tasks_api(
    page: int = Query(1, gt=0),
    session=Depends(get_session),
    token_payload=Depends(verify_token)
):
    skip = (page - 1) * 10
    tasks = await get_tasks(session, skip, 10)
    
    return tasks

@app.put("/tasks/{task_id}", response_model=TaskOut)
async def update_task_api(
    task_id: str,
    task: TaskUpdate,
    session=Depends(get_session),
    token_payload=Depends(verify_token)
):
    updated_task = await update_task(session, task_id, task.dict(exclude_unset=True))
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")
    cache_key = f"task:{task_id}"
    await redis.delete(cache_key)
    await redis.set(cache_key, json.dumps(updated_task.__dict__), ex=CACHE_EXPIRE)
    return updated_task

@app.delete("/tasks/{task_id}")
async def delete_task_api(
    task_id: str,
    session=Depends(get_session),
    token_payload=Depends(verify_token)
):
    result = await delete_task(session, task_id)
    if not result:
        raise HTTPException(status_code=404, detail="Task not found")
    cache_key = f"task:{task_id}"
    await redis.delete(cache_key)
    return {"detail": "Task deleted"}
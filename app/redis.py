import aioredis
import os
from dotenv import load_dotenv

load_dotenv()


REDIS_HOST = os.getenv("REDIS_HOST")
REDIS_PORT = int(os.getenv("REDIS_PORT"))  
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD")

redis_url = f"redis://:{REDIS_PASSWORD}@{REDIS_HOST}:{REDIS_PORT}"

redis = aioredis.from_url(redis_url, ssl=True)

async def get_cached_task(task_id: str):
    task = await redis.get(f"task:{task_id}")
    if task:
        return task.decode("utf-8")
    return None

async def cache_task(task_id: str, task_data: str, expire=300):
    await redis.set(f"task:{task_id}", task_data, ex=expire)

async def invalidate_task_cache(task_id: str):
    await redis.delete(f"task:{task_id}")
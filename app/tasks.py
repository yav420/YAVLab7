import asyncio
import time
import logging
import httpx
from app.storage import update_task, task_queue

logger = logging.getLogger(__name__)


async def long_running_task(task_id: str, input_data: dict, callback_url: str = None):
    try:
        total_steps = 10
        for step in range(1, total_steps + 1):
            await asyncio.sleep(1)
            update_task(task_id, "running", {"progress": step, "total": total_steps})

        result = {"output": f"Processed {input_data.get('name', 'unknown')}"}
        update_task(task_id, "completed", result)

        if callback_url:
            await send_callback(callback_url, task_id, result)

    except Exception as e:
        error_result = {"error": str(e)}
        update_task(task_id, "error", error_result)

        if callback_url:
            await send_callback(callback_url, task_id, error_result)


def sync_cpu_bound(data: dict) -> dict:
    time.sleep(3)
    return {"computed": data.get("value", 0) * 2}


async def send_callback(callback_url: str, task_id: str, result: dict, max_retries: int = 3):
    for attempt in range(max_retries):
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.post(
                    callback_url,
                    json={
                        "task_id": task_id,
                        "result": result,
                        "attempt": attempt + 1
                    },
                    headers={"Content-Type": "application/json"}
                )
                response.raise_for_status()
                logger.info(f" Callback sent to {callback_url} for task {task_id}")
                return
        except Exception as e:
            logger.warning(f" Callback attempt {attempt + 1} failed for {callback_url}: {e}")
            if attempt < max_retries - 1:
                await asyncio.sleep(2 ** attempt)
            else:
                logger.error(f" Callback failed after {max_retries} attempts: {e}")

async def queue_worker():
    logger.info(" Queue worker started")
    while True:
        task_id, input_data, callback_url = await task_queue.get()
        logger.info(f" Processing task from queue: {task_id}")

        try:
            await long_running_task(task_id, input_data, callback_url)
            logger.info(f" Task completed: {task_id}")
        except Exception as e:
            logger.error(f" Task error {task_id}: {e}")
        finally:
            task_queue.task_done()
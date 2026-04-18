import asyncio
import time
import logging
import httpx
from app.storage import update_task, task_queue

logger = logging.getLogger(__name__)


async def long_running_task(task_id: str, input_data: dict, callback_url: str = None):
    logger.info(f" Starting task {task_id} with input: {input_data}")

    try:
        total_steps = 10
        for step in range(1, total_steps + 1):
            await asyncio.sleep(1)
            update_task(task_id, "running", {"progress": step, "total": total_steps})
            logger.debug(f" Task {task_id} progress: {step}/{total_steps}")

        result = {"output": f"Processed {input_data.get('name', 'unknown')}"}
        update_task(task_id, "completed", result)
        logger.info(f" Task {task_id} completed with result: {result}")

        if callback_url:
            logger.info(f" Sending callback to {callback_url} for task {task_id}")
            await send_callback(callback_url, task_id, result)

    except Exception as e:
        error_result = {"error": str(e)}
        update_task(task_id, "error", error_result)
        logger.error(f" Task {task_id} failed with exception: {e}", exc_info=True)

        if callback_url:
            logger.warning(f" Sending error callback to {callback_url} for task {task_id}")
            await send_callback(callback_url, task_id, error_result)


def sync_cpu_bound(data: dict) -> dict:
    logger.info(f" Starting CPU-bound computation with  {data}")
    time.sleep(3)
    result = {"computed": data.get("value", 0) * 2}
    logger.info(f" CPU-bound computation completed: {result}")
    return result


async def send_callback(callback_url: str, task_id: str, result: dict, max_retries: int = 3):
    for attempt in range(max_retries):
        try:
            logger.info(f" Callback attempt {attempt + 1}/{max_retries} to {callback_url}")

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

            logger.info(f" Callback successfully sent to {callback_url} (attempt {attempt + 1})")
            return

        except httpx.HTTPStatusError as e:
            logger.warning(f" HTTP error on attempt {attempt + 1}: {e.response.status_code}")
        except httpx.RequestError as e:
            logger.warning(f" Request error on attempt {attempt + 1}: {e}")
        except Exception as e:
            logger.warning(f" Unexpected error on attempt {attempt + 1}: {e}")

        if attempt < max_retries - 1:
            wait_time = 2 ** attempt
            logger.info(f" Waiting {wait_time}s before retry...")
            await asyncio.sleep(wait_time)
        else:
            logger.error(f" Callback failed after {max_retries} attempts to {callback_url}")

async def queue_worker():
    logger.info(" Queue worker started")

    while True:
        task_id, input_data, callback_url = await task_queue.get()
        logger.info(f" Task {task_id} picked from queue")

        try:
            await long_running_task(task_id, input_data, callback_url)
            logger.info(f" Task {task_id} processed successfully")
        except Exception as e:
            logger.error(f" Worker error processing task {task_id}: {e}", exc_info=True)
        finally:
            task_queue.task_done()
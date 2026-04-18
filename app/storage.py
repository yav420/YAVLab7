from typing import Any, Dict, Optional
from uuid import uuid4
from asyncio import Queue
import logging

logger = logging.getLogger(__name__)

tasks_storage: Dict[str, Any] = {}
task_queue: Queue = Queue()

def create_task(callback_url: Optional[str] = None) -> str:
    task_id = str(uuid4())
    tasks_storage[task_id] = {
        "status": "pending",
        "result": None,
        "callback_url": callback_url
    }
    logger.info(f" Task created: {task_id} (callback: {callback_url})")
    return task_id


def update_task(task_id: str, status: str, result: Any = None):
    if task_id in tasks_storage:
        old_status = tasks_storage[task_id]["status"]
        tasks_storage[task_id]["status"] = status
        if result is not None:
            tasks_storage[task_id]["result"] = result

        logger.info(f" Task {task_id} status changed: {old_status} → {status}")

        if status == "completed":
            logger.info(f" Task {task_id} completed successfully")
        elif status == "error":
            logger.error(f" Task {task_id} failed: {result}")


def get_task(task_id: str):
    task = tasks_storage.get(task_id)
    if task:
        logger.debug(f" Task {task_id} retrieved: {task['status']}")
        return {k: v for k, v in task.items() if k != 'callback_url'}
    logger.warning(f" Task {task_id} not found")
    return None
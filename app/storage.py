from typing import Any, Dict, Optional
from uuid import uuid4
from asyncio import Queue

tasks_storage: Dict[str, Any] = {}
task_queue: Queue = Queue()

def create_task(callback_url: Optional[str] = None) -> str:
    task_id = str(uuid4())
    tasks_storage[task_id] = {
        "status": "pending",
        "result": None,
        "callback_url": callback_url
    }
    return task_id


def update_task(task_id: str, status: str, result: Any = None):
    if task_id in tasks_storage:
        tasks_storage[task_id]["status"] = status
        if result is not None:
            tasks_storage[task_id]["result"] = result


def get_task(task_id: str):
    task = tasks_storage.get(task_id)
    if task:
        return {k: v for k, v in task.items() if k != 'callback_url'}
    return None
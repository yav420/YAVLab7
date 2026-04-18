from fastapi import APIRouter, BackgroundTasks, HTTPException, Body
from app.storage import create_task, get_task, task_queue
from app.tasks import long_running_task, sync_cpu_bound
import asyncio
import logging
from pydantic import BaseModel, HttpUrl
from typing import Optional

logger = logging.getLogger(__name__)
router = APIRouter(tags=["tasks"])

class ProcessRequest(BaseModel):
    name: str
    callback_url: Optional[HttpUrl] = None

def send_email(email: str, message: str):
    import time
    logger.info(f" Sending email to {email}")
    time.sleep(2)
    logger.info(f" Email sent to {email}: {message}")

@router.post("/notify/email", tags=["notifications"])
async def notify_email(email: str, message: str, background_tasks: BackgroundTasks):
    logger.info(f" Email notification requested: {email} - {message}")
    background_tasks.add_task(send_email, email, message)
    return {"status": "email will be sent in background"}


@router.post("/tasks/process")
async def start_processing(request: ProcessRequest):
    logger.info(f" Processing request received: name={request.name}, callback={request.callback_url}")

    callback_url_str = str(request.callback_url) if request.callback_url else None
    task_id = create_task(callback_url_str)
    input_data = {"name": request.name}

    await task_queue.put((task_id, input_data, callback_url_str))

    logger.info(f" Task {task_id} queued successfully")
    return {"task_id": task_id, "queued": True}

@router.get("/tasks/{task_id}")
async def get_task_status(task_id: str):
    logger.debug(f" Status request for task {task_id}")
    task = get_task(task_id)
    if not task:
        logger.warning(f" Task {task_id} not found")
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.post("/tasks/compute")
async def compute_sync(data: dict):
    logger.info(f" Compute request received: {data}")
    result = await asyncio.to_thread(sync_cpu_bound, data)
    logger.info(f" Compute result: {result}")
    return result
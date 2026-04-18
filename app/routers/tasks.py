from fastapi import APIRouter, BackgroundTasks, HTTPException, Body
from app.storage import create_task, get_task, task_queue
from app.tasks import long_running_task, sync_cpu_bound
import asyncio
from pydantic import BaseModel, HttpUrl
from typing import Optional
router = APIRouter(tags=["tasks"])

class ProcessRequest(BaseModel):
    name: str
    callback_url: Optional[HttpUrl] = None

def send_email(email: str, message: str):
    time.sleep(2)
    print(f" Email sent to {email}: {message}")

@router.post("/notify/email", tags=["notifications"])
async def notify_email(email: str, message: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email, email, message)
    return {"status": "email will be sent in background"}

@router.post("/tasks/process")
@router.post("/tasks/process")
async def start_processing(request: ProcessRequest):
    callback_url_str = str(request.callback_url) if request.callback_url else None
    task_id = create_task(callback_url_str)
    input_data = {"name": request.name}

    await task_queue.put((task_id, input_data, callback_url_str))

    return {"task_id": task_id, "queued": True}

@router.get("/tasks/{task_id}")
async def get_task_status(task_id: str):
    task = get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.post("/tasks/compute")
async def compute_sync(data: dict):
    result = await asyncio.to_thread(sync_cpu_bound, data)
    return result
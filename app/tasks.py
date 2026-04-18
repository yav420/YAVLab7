import asyncio
import time
from app.storage import update_task, task_queue


async def long_running_task(task_id: str, input_data: dict):
    try:
        total_steps = 10
        for step in range(1, total_steps + 1):
            await asyncio.sleep(1)
            update_task(task_id, "running", {"progress": step, "total": total_steps})

        result = {"output": f"Processed {input_data.get('name', 'unknown')}"}
        update_task(task_id, "completed", result)

    except Exception as e:
        update_task(task_id, "error", {"error": str(e)})


def sync_cpu_bound(data: dict) -> dict:
    time.sleep(3)
    return {"computed": data.get("value", 0) * 2}


async def queue_worker():
    print(" Queue worker started")
    while True:
        task_id, input_data = await task_queue.get()
        print(f" Processing task from queue: {task_id}")

        try:
            await long_running_task(task_id, input_data)
            print(f" Task completed: {task_id}")
        except Exception as e:
            print(f" Task error {task_id}: {e}")
            update_task(task_id, "error", {"error": str(e)})
        finally:
            task_queue.task_done()
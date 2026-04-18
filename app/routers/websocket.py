from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.storage import get_task
import asyncio

router = APIRouter(tags=["websocket"])


@router.websocket("/ws/task/{task_id}")
async def websocket_task_status(websocket: WebSocket, task_id: str):
    await websocket.accept()
    print(f" WebSocket connected for task: {task_id}")

    try:
        while True:
            task = get_task(task_id)

            if not task:
                await websocket.send_json({"error": "Task not found"})
                break

            await websocket.send_json(task)

            if task["status"] in ("completed", "error"):
                print(f" Task {task_id} finished, closing WebSocket")
                break

            await asyncio.sleep(1)

    except WebSocketDisconnect:
        print(f" Client disconnected for task {task_id}")
    except Exception as e:
        print(f" WebSocket error: {e}")
        await websocket.close()
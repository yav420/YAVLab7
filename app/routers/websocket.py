from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.storage import get_task
import asyncio
import logging

logger = logging.getLogger(__name__)

router = APIRouter(tags=["websocket"])


@router.websocket("/ws/task/{task_id}")
async def websocket_task_status(websocket: WebSocket, task_id: str):
    await websocket.accept()
    logger.info(f" WebSocket connected for task: {task_id}")

    try:
        while True:
            task = get_task(task_id)

            if not task:
                logger.warning(f" Task {task_id} not found for WebSocket client")
                await websocket.send_json({"error": "Task not found"})
                break

            await websocket.send_json(task)

            if task["status"] in ("completed", "error"):
                logger.info(f" Task {task_id} finished, closing WebSocket connection")
                break

            await asyncio.sleep(1)

    except WebSocketDisconnect:
        logger.info(f" WebSocket client disconnected for task {task_id}")
    except Exception as e:
        logger.error(f" WebSocket error for task {task_id}: {e}", exc_info=True)
        await websocket.close()
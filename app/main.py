from fastapi import FastAPI
from app.config import settings
from app.routers import tasks_router, websocket_router
from app.tasks import queue_worker
import asyncio
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("app.log", encoding="utf-8")
    ]
)

logger = logging.getLogger(__name__)
app = FastAPI(title=settings.app_name)
app.include_router(tasks_router)
app.include_router(websocket_router)

@app.on_event("startup")
async def startup_event():
    logger.info(" Application started")
    logger.info(" Logging configured successfully")
    asyncio.create_task(queue_worker())
@app.get("/")
async def root():
    return {"message": "Hello, Async FastAPI!"}

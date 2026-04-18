from fastapi import APIRouter

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/test")
async def test():
    return {"status": "tasks router works"}
from fastapi import APIRouter

router = APIRouter(prefix="/ws", tags=["websocket"])

@router.get("/test")
async def test():
    return {"status": "websocket router works"}
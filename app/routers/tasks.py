from fastapi import APIRouter

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/ping")
async def ping():
    return {"status": "ok"}
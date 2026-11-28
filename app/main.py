from fastapi import FastAPI
from app.config import settings
from app.routers.tasks import router as tasks_router
from app.routers.websocket import router as websocket_router

app = FastAPI(title=settings.app_name)

app.include_router(tasks_router)
app.include_router(websocket_router)

@app.get("/")
async def root():
    return {"message": "Hello, Async FastAPI!"}
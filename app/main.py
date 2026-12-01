from fastapi import FastAPI

from app.core.config import settings
from app.routes.health import router as health_router

app = FastAPI(
    title=settings.app_name,
    description="A distributed movie ticket booking backend",
    version="0.1.0",
)

app.include_router(health_router, prefix="/health", tags=["Health"])
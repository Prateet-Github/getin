from fastapi import FastAPI

from app.core.config import settings
from app.api.routes.health import router as health_router
from app.api.routes.auth import router as auth_router
from app.api.routes.show import router as shows_router
from app.api.routes.seat import router as seats_router
from app.api.routes.show_seat import router as show_seats_router
from app.api.routes.booking import router as bookings_router

app = FastAPI(
    title=settings.app_name,
    description="A distributed movie ticket booking backend",
    version="0.1.0",
)

app.include_router(health_router, prefix="/health", tags=["Health"])
app.include_router(auth_router, prefix="/auth", tags=["Authentication"])
app.include_router(shows_router, prefix="/shows", tags=["Shows"])
app.include_router(seats_router)
app.include_router(show_seats_router)
app.include_router(bookings_router)
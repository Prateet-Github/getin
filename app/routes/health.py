from fastapi import APIRouter

from app.controllers.health import health_check

router = APIRouter()

@router.get("/")
def health():
    return health_check()

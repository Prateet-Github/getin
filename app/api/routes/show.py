from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.controllers import show as show_controller
from app.db.session import get_db
from app.schemas.show import ShowCreate, ShowResponse
from app.api.dependencies import get_current_user
from app.models.user import User

router = APIRouter()

@router.post(
    "/",
    response_model=ShowResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_show(
    payload: ShowCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return show_controller.create(db, payload)
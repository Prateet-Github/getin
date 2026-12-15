from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.schemas.show import ShowCreate, ShowResponse
from app.services.show import create_show

def create(
    db: Session,
    payload: ShowCreate,
) -> ShowResponse:
    try:
        show = create_show(db, payload)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    return ShowResponse.model_validate(show)
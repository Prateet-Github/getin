from decimal import Decimal
import uuid
from datetime import datetime

from pydantic import BaseModel, Field

from app.models.show_seat import SeatStatus

class SeatHoldRequest(BaseModel):
    show_id: uuid.UUID
    seat_ids: list[uuid.UUID] = Field(min_length=1)

class SeatHoldResponse(BaseModel):
    show_id: uuid.UUID
    seat_ids: list[uuid.UUID]
    locked_until: datetime

class SeatReleaseRequest(BaseModel):
    show_id: uuid.UUID
    seat_ids: list[uuid.UUID] = Field(min_length=1)

class SeatReleaseResponse(BaseModel):
    show_id: uuid.UUID
    seat_ids: list[uuid.UUID]
    released_at: datetime

class SeatAvailabilityItem(BaseModel):
    seat_id: uuid.UUID
    row: str
    number: int
    seat_type: str
    price: Decimal
    status: SeatStatus
    locked_until: datetime | None = None

class SeatAvailabilityResponse(BaseModel):
    show_id: uuid.UUID
    seats: list[SeatAvailabilityItem]    
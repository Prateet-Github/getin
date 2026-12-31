import uuid
from datetime import datetime

from pydantic import BaseModel, Field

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
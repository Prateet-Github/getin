import uuid
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field

class BookingCreateRequest(BaseModel):
    show_id: uuid.UUID
    seat_ids: list[uuid.UUID] = Field(min_length=1)

class BookingSeatResponse(BaseModel):
    seat_id: uuid.UUID
    row: str
    number: int
    seat_type: str
    price: Decimal

class BookingResponse(BaseModel):
    id: uuid.UUID
    show_id: uuid.UUID
    status: str
    total_amount: Decimal
    created_at: datetime
    confirmed_at: datetime
    seats: list[BookingSeatResponse]
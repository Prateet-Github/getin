from datetime import datetime
import uuid

from pydantic import BaseModel, Field, ConfigDict

from decimal import Decimal

class ShowCreate(BaseModel):
    movie_id: uuid.UUID
    screen_id: uuid.UUID
    start_time: datetime
    end_time: datetime
    seat_price: Decimal = Field(
        gt=0,
        max_digits=10,
        decimal_places=2,
    )

class ShowResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    movie_id: uuid.UUID
    screen_id: uuid.UUID
    start_time: datetime
    end_time: datetime
    created_at: datetime
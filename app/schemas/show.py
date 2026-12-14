from datetime import datetime
import uuid

from pydantic import BaseModel, Field

class ShowCreate(BaseModel):
    movie_id: uuid.UUID
    screen_id: uuid.UUID
    start_time: datetime
    end_time: datetime
    seat_price: float = Field(gt=0)
from datetime import datetime
import uuid

from pydantic import BaseModel, Field, ConfigDict

class ShowCreate(BaseModel):
    movie_id: uuid.UUID
    screen_id: uuid.UUID
    start_time: datetime
    end_time: datetime
    seat_price: float = Field(gt=0)

class ShowResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    movie_id: uuid.UUID
    screen_id: uuid.UUID
    start_time: datetime
    end_time: datetime
    created_at: datetime
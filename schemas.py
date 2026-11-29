from datetime import date
from typing import Optional
from pydantic import BaseModel, ConfigDict
class WorkoutSessionCreate(BaseModel):
    type: str
    date: date
    duration_min: int
    notes: Optional[str] = None
class WorkoutSessionResponse(BaseModel):
    id:int
    type: str
    date: date
    duration_min: int
    notes: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class RoutineCreate(BaseModel):
    title: str = Field(min_length=1, max_length=180)
    category: str = "Deep Work"
    scheduled_time: str = "09:00"
    priority: str = "MED"
    block: str = "Deep Work"
    description: str = ""

class RoutineUpdate(BaseModel):
    title: str | None = None
    category: str | None = None
    scheduled_time: str | None = None
    priority: str | None = None
    block: str | None = None
    description: str | None = None
    completed: bool | None = None

class RoutineOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    category: str
    scheduled_time: str
    priority: str
    block: str
    description: str
    completed: bool

class SessionCreate(BaseModel):
    topic: str = Field(min_length=1, max_length=180)
    duration_minutes: int = Field(ge=1, le=1440)
    flow_rating: int = Field(default=3, ge=1, le=5)
    notes: str = ""

class SessionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    topic: str
    duration_minutes: int
    flow_rating: int
    notes: str
    started_at: datetime

class ResetCreate(BaseModel):
    reflection: str = ""
    energy_state: str = "Steady"

class DailyStateOut(BaseModel):
    day_key: str
    reflection: str
    energy_state: str
    reset_done: bool

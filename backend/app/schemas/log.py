"""Log schemas."""
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class LogResponse(BaseModel):
    id: int
    user_id: int | None
    user_email: str | None
    action: str
    description: str
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)

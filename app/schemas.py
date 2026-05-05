from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

class TaskRequest(BaseModel):
    title: str = Field(min_length=3)
    description: Optional[str] = None
    is_completed: Optional[bool] = False
    created_at: datetime = datetime.today()
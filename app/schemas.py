from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

class TaskCreate(BaseModel):
    title: str = Field(min_length=3)
    description: Optional[str] = None
    is_completed: Optional[bool] = False

    model_config = {"json_schema_extra": {"example":
            {
            "title": "...",
            "description": "..",
            "is_completed": "false",
            }
        }
    }


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(min_length=3, default=None)
    description: Optional[str] = None
    is_completed: Optional[bool] = None

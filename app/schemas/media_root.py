from datetime import datetime

from pydantic import BaseModel, ConfigDict


class MediaRootCreate(BaseModel):
    name: str
    root_path: str


class MediaRootResponse(BaseModel):
    id: int
    name: str
    root_path: str
    is_active: bool
    last_scanned_at: datetime | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
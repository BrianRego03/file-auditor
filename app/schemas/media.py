
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class MediaFileResponse(BaseModel):
    id: int
    root_id: int
    filename: str
    original_path: str
    relative_path: str
    extension: str
    mime_type: str | None
    file_size: int
    width: int | None
    height: int | None
    captured_at: datetime | None
    modified_at: datetime | None
    sha256: str
    is_available: bool
    is_protected: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

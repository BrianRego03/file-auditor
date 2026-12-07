from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ScanJobResponse(BaseModel):
    id: int
    root_id: int
    status: str
    files_found: int
    files_processed: int
    files_skipped: int
    errors_count: int
    error_message: str | None
    started_at: datetime | None
    completed_at: datetime | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
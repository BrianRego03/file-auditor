
from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    DateTime,
    ForeignKey,
    Text,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class ScanJob(Base):
    __tablename__ = "scan_jobs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    root_id: Mapped[int] = mapped_column(
        ForeignKey("media_roots.id"),
        nullable=False,
        index=True
    )

    root = relationship("MediaRoot")

    status: Mapped[str] = mapped_column(
        String(20),
        default="pending",
        nullable=False
    )

    files_found: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    files_processed: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    files_skipped: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    errors_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    Text,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class CleanupRun(Base):
    __tablename__ = "cleanup_runs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    mode: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="pending",
        nullable=False
    )

    total_files: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    successful_actions: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    failed_actions: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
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

    actions = relationship(
        "CleanupAction",
        back_populates="cleanup_run",
        cascade="all, delete-orphan"
    )


class CleanupAction(Base):
    __tablename__ = "cleanup_actions"

    __table_args__ = (
    UniqueConstraint(
        "cleanup_run_id",
        "media_file_id",
        name="uq_cleanup_run_media_file"
    ),
)

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    cleanup_run_id: Mapped[int] = mapped_column(
        ForeignKey("cleanup_runs.id"),
        nullable=False,
        index=True
    )

    media_file_id: Mapped[int] = mapped_column(
        ForeignKey("media_files.id"),
        nullable=False,
        index=True
    )

    cleanup_run = relationship(
        "CleanupRun",
        back_populates="actions"
    )

    media_file = relationship("MediaFile")

    action_type: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    source_path: Mapped[str] = mapped_column(
        String(1000),
        nullable=False
    )

    destination_path: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="pending",
        nullable=False
    )

    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    executed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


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


class ReviewDecision(Base):
    __tablename__ = "review_decisions"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    duplicate_group_id: Mapped[int] = mapped_column(
        ForeignKey("duplicate_groups.id"),
        nullable=False,
        index=True
    )

    media_file_id: Mapped[int] = mapped_column(
        ForeignKey("media_files.id"),
        nullable=False,
        index=True
    )

    decision: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    decided_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    duplicate_group = relationship("DuplicateGroup")

    media_file = relationship("MediaFile")

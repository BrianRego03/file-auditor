
from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    BigInteger,
    Boolean,
    DateTime,
    ForeignKey,
    Text,
    UniqueConstraint,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class MediaFile(Base):

    __tablename__ = "media_files"

    __table_args__ = (
        UniqueConstraint(
            "root_id",
            "relative_path",
            name="uq_media_root_relative_path"
        ),
    )

    # Primary key
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # Relationship with MediaRoot
    root_id: Mapped[int] = mapped_column(
        ForeignKey("media_roots.id"),
        nullable=False,
        index=True
    )

    root = relationship("MediaRoot")

    # Basic file information
    filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    original_path: Mapped[str] = mapped_column(
        String(1000),
        nullable=False
    )

    relative_path: Mapped[str] = mapped_column(
        String(1000),
        nullable=False
    )

    extension: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    mime_type: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    file_size: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False
    )

    # Image dimensions
    width: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    height: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    # Image dates
    captured_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    date_source: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True
    )

    modified_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    # Duplicate detection
    sha256: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
        index=True
    )

    phash: Mapped[str | None] = mapped_column(
        String(64),
        nullable=True,
        index=True
    )

    # File availability and protection
    is_available: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    is_protected: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    # Record timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

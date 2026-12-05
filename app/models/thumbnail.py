
from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    BigInteger,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class MediaThumbnail(Base):
    __tablename__ = "media_thumbnails"

    __table_args__ = (
        UniqueConstraint(
            "media_file_id",
            "variant",
            name="uq_thumbnail_media_variant"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    media_file_id: Mapped[int] = mapped_column(
        ForeignKey("media_files.id"),
        nullable=False,
        index=True
    )

    media_file = relationship("MediaFile")

    variant: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    thumbnail_path: Mapped[str] = mapped_column(
        String(1000),
        nullable=False
    )

    width: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    height: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    format: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    file_size: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

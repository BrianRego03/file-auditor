
from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    Boolean,
    Float,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class DuplicateGroup(Base):
    __tablename__ = "duplicate_groups"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    detection_type: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="pending",
        nullable=False
    )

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

    members = relationship(
        "DuplicateGroupMember",
        back_populates="duplicate_group",
        cascade="all, delete-orphan"
    )


class DuplicateGroupMember(Base):
    __tablename__ = "duplicate_group_members"

    __table_args__ = (
        UniqueConstraint(
            "duplicate_group_id",
            "media_file_id",
            name="uq_duplicate_group_member"
        ),
        CheckConstraint(
            "similarity_score IS NULL OR "
            "(similarity_score >= 0 AND similarity_score <= 1)",
            name="ck_duplicate_similarity_score"
        ),
    )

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

    duplicate_group = relationship(
        "DuplicateGroup",
        back_populates="members"
    )

    media_file = relationship("MediaFile")

    is_representative: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    similarity_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

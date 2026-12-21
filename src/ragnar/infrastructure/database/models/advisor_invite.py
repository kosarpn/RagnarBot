
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ragnar.infrastructure.database.base import Base

if TYPE_CHECKING:
    from ragnar.infrastructure.database.models.advisor import AdvisorProfile


class AdvisorInvite(Base):
    __tablename__ = "advisor_invites"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    advisor_id: Mapped[int] = mapped_column(
        ForeignKey("advisor_profiles.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    token_hash: Mapped[str] = mapped_column(
        String(64),
        unique=True,
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        server_default=text("true"),
    )

    expires_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    advisor: Mapped[AdvisorProfile] = relationship(
        "AdvisorProfile",
        back_populates="invites",
    )

    def __repr__(self) -> str:
        return (
            f"AdvisorInvite(id={self.id}, "
            f"advisor_id={self.advisor_id}, "
            f"is_active={self.is_active})"
        )

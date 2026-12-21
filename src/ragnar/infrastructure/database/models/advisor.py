
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ragnar.infrastructure.database.base import Base

if TYPE_CHECKING:
    from ragnar.infrastructure.database.models.advisor_invite import AdvisorInvite
    from ragnar.infrastructure.database.models.student import StudentProfile
    from ragnar.infrastructure.database.models.user import User


class AdvisorProfile(Base):
    __tablename__ = "advisor_profiles"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
    )

    display_name: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    bio: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    user: Mapped[User] = relationship(
        "User",
        back_populates="advisor_profile",
    )

    students: Mapped[list[StudentProfile]] = relationship(
        "StudentProfile",
        back_populates="advisor",
    )

    invites: Mapped[list[AdvisorInvite]] = relationship(
        "AdvisorInvite",
        back_populates="advisor",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return (
            f"AdvisorProfile(id={self.id}, "
            f"user_id={self.user_id})"
        )


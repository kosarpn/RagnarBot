
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ragnar.infrastructure.database.base import Base

if TYPE_CHECKING:
    from ragnar.infrastructure.database.models.advisor import AdvisorProfile
    from ragnar.infrastructure.database.models.user import User


class StudentProfile(Base):
    __tablename__ = "student_profiles"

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

    advisor_id: Mapped[int | None] = mapped_column(
        ForeignKey("advisor_profiles.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    user: Mapped[User] = relationship(
        "User",
        back_populates="student_profile",
    )

    advisor: Mapped[AdvisorProfile | None] = relationship(
        "AdvisorProfile",
        back_populates="students",
    )

    def __repr__(self) -> str:
        return (
            f"StudentProfile(id={self.id}, "
            f"user_id={self.user_id}, "
            f"advisor_id={self.advisor_id})"
        )

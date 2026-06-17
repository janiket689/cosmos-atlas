from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any

from sqlalchemy import Float, ForeignKey, Index, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.db.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.star import Star


class Planet(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "planets"
    __table_args__ = (
        Index(
            "ix_planets_name_trgm",
            "name",
            postgresql_using="gin",
            postgresql_ops={"name": "gin_trgm_ops"},
        ),
        Index("ix_planets_slug", "slug", unique=True),
        Index("ix_planets_star_id", "star_id"),
        Index("ix_planets_planet_type", "planet_type"),
    )

    star_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("stars.id", ondelete="CASCADE"),
        nullable=False,
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    planet_type: Mapped[str | None] = mapped_column(String(50))
    orbital_period_days: Mapped[float | None] = mapped_column(Float)
    gravity_m_s2: Mapped[float | None] = mapped_column(Float)
    atmosphere: Mapped[dict[str, Any] | None] = mapped_column(JSONB)

    star: Mapped[Star] = relationship(back_populates="planets")

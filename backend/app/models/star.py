from __future__ import annotations

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Float, ForeignKey, Index, Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.db.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.galaxy import Galaxy
    from app.models.planet import Planet


class Star(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "stars"
    __table_args__ = (
        Index(
            "ix_stars_name_trgm",
            "name",
            postgresql_using="gin",
            postgresql_ops={"name": "gin_trgm_ops"},
        ),
        Index("ix_stars_slug", "slug", unique=True),
        Index("ix_stars_galaxy_id", "galaxy_id"),
        Index("ix_stars_spectral_type", "spectral_type"),
    )

    galaxy_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("galaxies.id", ondelete="CASCADE"),
        nullable=False,
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    spectral_type: Mapped[str | None] = mapped_column(String(20))
    luminosity: Mapped[float | None] = mapped_column(Float)
    surface_temperature_k: Mapped[int | None] = mapped_column(Integer)
    age_million_years: Mapped[float | None] = mapped_column(Float)

    galaxy: Mapped[Galaxy] = relationship(back_populates="stars")
    planets: Mapped[list[Planet]] = relationship(
        back_populates="star",
        cascade="all, delete-orphan",
    )

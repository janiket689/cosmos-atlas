from __future__ import annotations

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Float, ForeignKey, Index, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.db.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.galaxy import Galaxy


class BlackHole(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "black_holes"
    __table_args__ = (
        Index(
            "ix_black_holes_name_trgm",
            "name",
            postgresql_using="gin",
            postgresql_ops={"name": "gin_trgm_ops"},
        ),
        Index("ix_black_holes_slug", "slug", unique=True),
        Index("ix_black_holes_galaxy_id", "galaxy_id"),
        Index("ix_black_holes_black_hole_type", "black_hole_type"),
    )

    galaxy_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("galaxies.id", ondelete="CASCADE"),
        nullable=False,
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    event_horizon_radius_km: Mapped[float | None] = mapped_column(Float)
    black_hole_type: Mapped[str | None] = mapped_column(String(50))
    spin_parameter: Mapped[float | None] = mapped_column(Float)

    galaxy: Mapped[Galaxy] = relationship(back_populates="black_holes")

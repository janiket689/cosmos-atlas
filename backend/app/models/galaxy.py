from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, Float, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.db.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.black_hole import BlackHole
    from app.models.star import Star


class Galaxy(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "galaxies"
    __table_args__ = (
        Index(
            "ix_galaxies_name_trgm",
            "name",
            postgresql_using="gin",
            postgresql_ops={"name": "gin_trgm_ops"},
        ),
        Index("ix_galaxies_slug", "slug", unique=True),
        Index("ix_galaxies_galaxy_type", "galaxy_type"),
    )

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    galaxy_type: Mapped[str] = mapped_column(String(50), nullable=False)
    redshift: Mapped[float | None] = mapped_column(Float)
    number_of_stars: Mapped[int | None] = mapped_column(BigInteger)
    diameter_ly: Mapped[float | None] = mapped_column(Float)

    stars: Mapped[list[Star]] = relationship(
        back_populates="galaxy",
        cascade="all, delete-orphan",
    )
    black_holes: Mapped[list[BlackHole]] = relationship(
        back_populates="galaxy",
        cascade="all, delete-orphan",
    )

"""create mvp cosmos tables

Revision ID: 20260616_0002
Revises: 20260616_0001
Create Date: 2026-06-16 00:00:01.000000
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "20260616_0002"
down_revision: str | None = "20260616_0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "galaxies",
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("slug", sa.String(length=255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("galaxy_type", sa.String(length=50), nullable=False),
        sa.Column("redshift", sa.Float(), nullable=True),
        sa.Column("number_of_stars", sa.BigInteger(), nullable=True),
        sa.Column("diameter_ly", sa.Float(), nullable=True),
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("uuid_generate_v4()"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_galaxies_galaxy_type",
        "galaxies",
        ["galaxy_type"],
        unique=False,
    )
    op.create_index(
        "ix_galaxies_name_trgm",
        "galaxies",
        ["name"],
        unique=False,
        postgresql_using="gin",
        postgresql_ops={"name": "gin_trgm_ops"},
    )
    op.create_index("ix_galaxies_slug", "galaxies", ["slug"], unique=True)

    op.create_table(
        "black_holes",
        sa.Column("galaxy_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("slug", sa.String(length=255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("event_horizon_radius_km", sa.Float(), nullable=True),
        sa.Column("black_hole_type", sa.String(length=50), nullable=True),
        sa.Column("spin_parameter", sa.Float(), nullable=True),
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("uuid_generate_v4()"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(["galaxy_id"], ["galaxies.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_black_holes_black_hole_type",
        "black_holes",
        ["black_hole_type"],
        unique=False,
    )
    op.create_index(
        "ix_black_holes_galaxy_id",
        "black_holes",
        ["galaxy_id"],
        unique=False,
    )
    op.create_index(
        "ix_black_holes_name_trgm",
        "black_holes",
        ["name"],
        unique=False,
        postgresql_using="gin",
        postgresql_ops={"name": "gin_trgm_ops"},
    )
    op.create_index("ix_black_holes_slug", "black_holes", ["slug"], unique=True)

    op.create_table(
        "stars",
        sa.Column("galaxy_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("slug", sa.String(length=255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("spectral_type", sa.String(length=20), nullable=True),
        sa.Column("luminosity", sa.Float(), nullable=True),
        sa.Column("surface_temperature_k", sa.Integer(), nullable=True),
        sa.Column("age_million_years", sa.Float(), nullable=True),
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("uuid_generate_v4()"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(["galaxy_id"], ["galaxies.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_stars_galaxy_id", "stars", ["galaxy_id"], unique=False)
    op.create_index(
        "ix_stars_name_trgm",
        "stars",
        ["name"],
        unique=False,
        postgresql_using="gin",
        postgresql_ops={"name": "gin_trgm_ops"},
    )
    op.create_index("ix_stars_slug", "stars", ["slug"], unique=True)
    op.create_index("ix_stars_spectral_type", "stars", ["spectral_type"], unique=False)

    op.create_table(
        "planets",
        sa.Column("star_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("slug", sa.String(length=255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("planet_type", sa.String(length=50), nullable=True),
        sa.Column("orbital_period_days", sa.Float(), nullable=True),
        sa.Column("gravity_m_s2", sa.Float(), nullable=True),
        sa.Column("atmosphere", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("uuid_generate_v4()"),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(["star_id"], ["stars.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_planets_name_trgm",
        "planets",
        ["name"],
        unique=False,
        postgresql_using="gin",
        postgresql_ops={"name": "gin_trgm_ops"},
    )
    op.create_index(
        "ix_planets_planet_type",
        "planets",
        ["planet_type"],
        unique=False,
    )
    op.create_index("ix_planets_slug", "planets", ["slug"], unique=True)
    op.create_index("ix_planets_star_id", "planets", ["star_id"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_planets_star_id", table_name="planets")
    op.drop_index("ix_planets_slug", table_name="planets")
    op.drop_index("ix_planets_planet_type", table_name="planets")
    op.drop_index("ix_planets_name_trgm", table_name="planets", postgresql_using="gin")
    op.drop_table("planets")

    op.drop_index("ix_stars_spectral_type", table_name="stars")
    op.drop_index("ix_stars_slug", table_name="stars")
    op.drop_index("ix_stars_name_trgm", table_name="stars", postgresql_using="gin")
    op.drop_index("ix_stars_galaxy_id", table_name="stars")
    op.drop_table("stars")

    op.drop_index("ix_black_holes_slug", table_name="black_holes")
    op.drop_index(
        "ix_black_holes_name_trgm",
        table_name="black_holes",
        postgresql_using="gin",
    )
    op.drop_index("ix_black_holes_galaxy_id", table_name="black_holes")
    op.drop_index("ix_black_holes_black_hole_type", table_name="black_holes")
    op.drop_table("black_holes")

    op.drop_index("ix_galaxies_slug", table_name="galaxies")
    op.drop_index(
        "ix_galaxies_name_trgm",
        table_name="galaxies",
        postgresql_using="gin",
    )
    op.drop_index("ix_galaxies_galaxy_type", table_name="galaxies")
    op.drop_table("galaxies")

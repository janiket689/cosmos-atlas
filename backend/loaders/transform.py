import re
from uuid import UUID

import pandas as pd
from app.models import Galaxy, Star
from sqlalchemy import select
from sqlalchemy.orm import Session


def prepare_dataframe(
    entity: str,
    dataframe: pd.DataFrame,
    session: Session,
) -> pd.DataFrame:
    prepared = dataframe.copy()

    if "slug" not in prepared.columns and "name" in prepared.columns:
        prepared["slug"] = prepared["name"].apply(slugify)

    if entity == "stars":
        prepared = _resolve_foreign_key(
            dataframe=prepared,
            source_column="galaxy_name",
            target_column="galaxy_id",
            lookup=_build_name_lookup(session, Galaxy),
        )
        if (
            "temperature_k" in prepared.columns
            and "surface_temperature_k" not in prepared
        ):
            prepared["surface_temperature_k"] = prepared["temperature_k"]

    if entity == "planets":
        prepared = _resolve_foreign_key(
            dataframe=prepared,
            source_column="star_name",
            target_column="star_id",
            lookup=_build_name_lookup(session, Star),
        )

    if entity == "black_holes":
        prepared = _resolve_foreign_key(
            dataframe=prepared,
            source_column="galaxy_name",
            target_column="galaxy_id",
            lookup=_build_name_lookup(session, Galaxy),
        )

    return prepared


def slugify(value: object) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", str(value).lower()).strip("-")
    return slug or "unnamed"


def _resolve_foreign_key(
    dataframe: pd.DataFrame,
    source_column: str,
    target_column: str,
    lookup: dict[str, UUID],
) -> pd.DataFrame:
    if target_column in dataframe.columns or source_column not in dataframe.columns:
        return dataframe

    dataframe[target_column] = dataframe[source_column].apply(
        lambda value: lookup.get(slugify(value)),
    )
    return dataframe


def _build_name_lookup(
    session: Session,
    model: type[Galaxy] | type[Star],
) -> dict[str, UUID]:
    rows = session.execute(select(model.id, model.name, model.slug)).all()
    lookup: dict[str, UUID] = {}

    for object_id, name, slug in rows:
        lookup[slugify(name)] = object_id
        lookup[slugify(slug)] = object_id

    return lookup

from dataclasses import dataclass
from typing import Any, Literal

from app.models import BlackHole, Galaxy, Planet, Star

FieldType = Literal["float", "integer", "json", "string", "uuid"]


@dataclass(frozen=True)
class FieldSpec:
    name: str
    field_type: FieldType
    required: bool = False
    max_length: int | None = None


@dataclass(frozen=True)
class EntitySchema:
    name: str
    model: type[Any]
    fields: tuple[FieldSpec, ...]
    conflict_columns: tuple[str, ...] = ("slug",)

    @property
    def required_columns(self) -> set[str]:
        return {field.name for field in self.fields if field.required}

    @property
    def allowed_columns(self) -> set[str]:
        return {field.name for field in self.fields}


COMMON_FIELDS = (
    FieldSpec("id", "uuid"),
    FieldSpec("name", "string", required=True, max_length=255),
    FieldSpec("slug", "string", required=True, max_length=255),
    FieldSpec("description", "string"),
)


ENTITY_SCHEMAS: dict[str, EntitySchema] = {
    "galaxies": EntitySchema(
        name="galaxies",
        model=Galaxy,
        fields=(
            *COMMON_FIELDS,
            FieldSpec("galaxy_type", "string", required=True, max_length=50),
            FieldSpec("distance_ly", "float"),
            FieldSpec("redshift", "float"),
            FieldSpec("number_of_stars", "integer"),
            FieldSpec("diameter_ly", "float"),
        ),
    ),
    "stars": EntitySchema(
        name="stars",
        model=Star,
        fields=(
            *COMMON_FIELDS,
            FieldSpec("galaxy_name", "string", max_length=255),
            FieldSpec("galaxy_id", "uuid", required=True),
            FieldSpec("spectral_type", "string", max_length=20),
            FieldSpec("distance_ly", "float"),
            FieldSpec("mass_solar", "float"),
            FieldSpec("radius_solar", "float"),
            FieldSpec("temperature_k", "integer"),
            FieldSpec("luminosity", "float"),
            FieldSpec("surface_temperature_k", "integer"),
            FieldSpec("age_million_years", "float"),
        ),
    ),
    "planets": EntitySchema(
        name="planets",
        model=Planet,
        fields=(
            *COMMON_FIELDS,
            FieldSpec("star_name", "string", max_length=255),
            FieldSpec("star_id", "uuid", required=True),
            FieldSpec("planet_type", "string", max_length=50),
            FieldSpec("mass_earth", "float"),
            FieldSpec("radius_earth", "float"),
            FieldSpec("orbital_period_days", "float"),
            FieldSpec("has_life", "string", max_length=10),
            FieldSpec("gravity_m_s2", "float"),
            FieldSpec("atmosphere", "json"),
        ),
    ),
    "black_holes": EntitySchema(
        name="black_holes",
        model=BlackHole,
        fields=(
            *COMMON_FIELDS,
            FieldSpec("galaxy_name", "string", max_length=255),
            FieldSpec("galaxy_id", "uuid", required=True),
            FieldSpec("event_horizon_radius_km", "float"),
            FieldSpec("black_hole_type", "string", max_length=50),
            FieldSpec("mass_solar", "float"),
            FieldSpec("distance_ly", "float"),
            FieldSpec("spin_parameter", "float"),
        ),
    ),
}

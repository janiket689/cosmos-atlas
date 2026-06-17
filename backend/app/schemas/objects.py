from uuid import UUID

from pydantic import BaseModel, Field


class RelatedObject(BaseModel):
    id: UUID = Field(description="Unique related object identifier.")
    entity_type: str = Field(description="Cosmos entity type for this related object.")
    name: str = Field(description="Display name for the related object.")
    description: str | None = Field(
        default=None,
        description="Short related object description.",
    )


class ObjectDetail(BaseModel):
    id: UUID = Field(description="Unique object identifier.")
    entity_type: str = Field(description="Cosmos entity type for this object.")
    name: str = Field(description="Display name for the object.")
    description: str | None = Field(
        default=None,
        description="Short object description.",
    )
    related_objects: list[RelatedObject] = Field(
        default_factory=list,
        description="Directly related parent objects when available.",
    )
    planet_type: str | None = Field(
        default=None,
        description="Planet class, if present.",
    )
    spectral_type: str | None = Field(
        default=None,
        description="Star spectral type, if present.",
    )
    galaxy_type: str | None = Field(
        default=None,
        description="Galaxy morphology, if present.",
    )
    mass_solar: float | None = Field(
        default=None,
        description="Mass in solar masses, if present.",
    )
    distance_ly: float | None = Field(
        default=None,
        description="Distance from Earth in light-years, if present.",
    )

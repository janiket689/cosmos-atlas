from uuid import UUID

from pydantic import BaseModel, Field


class SearchResult(BaseModel):
    id: UUID = Field(description="Unique object identifier.")
    entity_type: str = Field(description="Cosmos entity type for this result.")
    name: str = Field(description="Display name for the object.")
    description: str | None = Field(
        default=None,
        description="Short object description.",
    )
    distance_ly: float | None = Field(
        default=None,
        description="Distance from Earth in light-years, when known.",
    )

from uuid import UUID

from pydantic import BaseModel, Field


class NearbyObject(BaseModel):
    id: UUID = Field(description="Unique nearby object identifier.")
    entity_type: str = Field(description="Cosmos entity type for this nearby object.")
    name: str = Field(description="Display name for the nearby object.")
    relationship: str = Field(description="Relationship to the requested object.")

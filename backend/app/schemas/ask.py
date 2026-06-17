from uuid import UUID

from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    entity_type: str = Field(
        description="Cosmos entity type to answer about.",
        examples=["planet"],
    )
    entity_id: UUID = Field(description="Unique object identifier.")
    question: str = Field(
        min_length=1,
        description="Question to answer using the object's stored fields.",
        examples=["Why is Earth habitable?"],
    )


class AskResponse(BaseModel):
    answer: str = Field(description="Concise answer generated from object context.")
    entity_name: str = Field(description="Display name of the object.")
    model: str = Field(description="OpenAI model used to generate the answer.")

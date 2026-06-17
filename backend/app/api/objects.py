from uuid import UUID

from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.db.session import SessionLocal, get_engine
from app.models.black_hole import BlackHole
from app.models.galaxy import Galaxy
from app.models.planet import Planet
from app.models.star import Star
from app.schemas.objects import ObjectDetail

router = APIRouter()

MODELS = {
    "planet": Planet,
    "star": Star,
    "galaxy": Galaxy,
    "black_hole": BlackHole,
}

LOAD_OPTIONS = {
    "planet": [selectinload(Planet.star)],
    "star": [selectinload(Star.galaxy)],
    "black_hole": [selectinload(BlackHole.galaxy)],
}


def _related_objects(entity: str, obj) -> list[dict[str, str | None]]:
    related = []

    if entity == "planet" and obj.star is not None:
        related.append(("star", obj.star))
    elif entity in {"star", "black_hole"} and obj.galaxy is not None:
        related.append(("galaxy", obj.galaxy))

    return [
        {
            "id": str(related_obj.id),
            "entity_type": related_entity,
            "name": related_obj.name,
            "description": related_obj.description,
        }
        for related_entity, related_obj in related
    ]


@router.get(
    "/objects/{entity}/{object_id}",
    response_model=ObjectDetail,
    summary="Get object details",
    description=(
        "Return one cosmos object by entity type and ID, including entity-specific "
        "metadata and direct parent objects when available."
    ),
    response_description="Cosmos object details.",
)
def get_object(entity: str, object_id: str):
    model = MODELS.get(entity)

    if model is None:
        raise HTTPException(404, "Unknown entity")

    try:
        object_uuid = UUID(object_id)
    except ValueError:
        raise HTTPException(404, "Object not found") from None

    with SessionLocal(bind=get_engine()) as db:
        query = (
            select(model)
            .where(model.id == object_uuid)
            .options(*LOAD_OPTIONS.get(entity, []))
        )
        obj = db.execute(query).scalars().first()

        if obj is None:
            raise HTTPException(404, "Object not found")

        response = {
            "id": str(obj.id),
            "entity_type": entity,
            "name": obj.name,
            "description": obj.description,
            "related_objects": _related_objects(entity, obj),
            "planet_type": getattr(obj, "planet_type", None),
            "spectral_type": getattr(obj, "spectral_type", None),
            "galaxy_type": getattr(obj, "galaxy_type", None),
            "mass_solar": getattr(obj, "mass_solar", None),
            "distance_ly": getattr(obj, "distance_ly", None),
        }

        return response

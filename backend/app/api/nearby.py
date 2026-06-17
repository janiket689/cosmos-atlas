from collections.abc import Iterable
from uuid import UUID

from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.db.session import SessionLocal, get_engine
from app.models.black_hole import BlackHole
from app.models.galaxy import Galaxy
from app.models.planet import Planet
from app.models.star import Star
from app.schemas.nearby import NearbyObject

router = APIRouter(tags=["nearby"])

MAX_NEARBY_RESULTS = 50
MODELS = {
    "planet": Planet,
    "star": Star,
    "galaxy": Galaxy,
    "black_hole": BlackHole,
}


def _nearby_object(entity_type: str, obj, relationship: str) -> dict[str, str]:
    return {
        "id": str(obj.id),
        "entity_type": entity_type,
        "name": obj.name,
        "relationship": relationship,
    }


def _deduplicate(results: Iterable[dict[str, str]]) -> list[dict[str, str]]:
    deduplicated = []
    seen = set()

    for result in results:
        key = (result["entity_type"], result["id"])
        if key in seen:
            continue

        seen.add(key)
        deduplicated.append(result)

        if len(deduplicated) >= MAX_NEARBY_RESULTS:
            break

    return deduplicated


@router.get(
    "/nearby/{entity}/{object_id}",
    response_model=list[NearbyObject],
    summary="Get nearby cosmos objects",
    description=(
        "Return objects related to a galaxy, star, planet, or black hole. Results "
        "include parent objects, orbiting planets, sibling planets, sibling stars, "
        "stars in a galaxy, and black holes in a galaxy depending on entity type."
    ),
    response_description="Nearby cosmos objects.",
)
def get_nearby(entity: str, object_id: str) -> list[dict[str, str]]:
    model = MODELS.get(entity)

    if model is None:
        raise HTTPException(404, "Unknown entity")

    try:
        object_uuid = UUID(object_id)
    except ValueError:
        raise HTTPException(404, "Object not found") from None

    with SessionLocal(bind=get_engine()) as db:
        obj = db.get(model, object_uuid)

        if obj is None:
            raise HTTPException(404, "Object not found")

        if entity == "planet":
            results = _nearby_for_planet(db, obj)
        elif entity == "star":
            results = _nearby_for_star(db, obj)
        elif entity == "galaxy":
            results = _nearby_for_galaxy(db, obj)
        else:
            results = _nearby_for_black_hole(db, obj)

    return _deduplicate(results)


def _nearby_for_planet(db, planet: Planet) -> list[dict[str, str]]:
    results = []

    star = db.get(Star, planet.star_id)
    if star is not None:
        results.append(_nearby_object("star", star, "parent_star"))

    sibling_planets = db.execute(
        select(Planet)
        .where(Planet.star_id == planet.star_id, Planet.id != planet.id)
        .order_by(Planet.name)
        .limit(MAX_NEARBY_RESULTS),
    ).scalars()
    results.extend(
        _nearby_object("planet", sibling, "sibling_planet")
        for sibling in sibling_planets
    )

    return results


def _nearby_for_star(db, star: Star) -> list[dict[str, str]]:
    planets = db.execute(
        select(Planet)
        .where(Planet.star_id == star.id)
        .order_by(Planet.name)
        .limit(MAX_NEARBY_RESULTS),
    ).scalars()
    results = [
        _nearby_object("planet", planet, "orbiting_planet")
        for planet in planets
    ]

    sibling_stars = db.execute(
        select(Star)
        .where(Star.galaxy_id == star.galaxy_id, Star.id != star.id)
        .order_by(Star.name)
        .limit(MAX_NEARBY_RESULTS),
    ).scalars()
    results.extend(
        _nearby_object("star", sibling, "sibling_star")
        for sibling in sibling_stars
    )

    return results


def _nearby_for_galaxy(db, galaxy: Galaxy) -> list[dict[str, str]]:
    stars = db.execute(
        select(Star)
        .where(Star.galaxy_id == galaxy.id)
        .order_by(Star.name)
        .limit(MAX_NEARBY_RESULTS),
    ).scalars()
    results = [_nearby_object("star", star, "galaxy_star") for star in stars]

    black_holes = db.execute(
        select(BlackHole)
        .where(BlackHole.galaxy_id == galaxy.id)
        .order_by(BlackHole.name)
        .limit(MAX_NEARBY_RESULTS),
    ).scalars()
    results.extend(
        _nearby_object("black_hole", black_hole, "galaxy_black_hole")
        for black_hole in black_holes
    )

    return results


def _nearby_for_black_hole(db, black_hole: BlackHole) -> list[dict[str, str]]:
    results = []

    galaxy = db.get(Galaxy, black_hole.galaxy_id)
    if galaxy is not None:
        results.append(_nearby_object("galaxy", galaxy, "parent_galaxy"))

    stars = db.execute(
        select(Star)
        .where(Star.galaxy_id == black_hole.galaxy_id)
        .order_by(Star.name)
        .limit(MAX_NEARBY_RESULTS),
    ).scalars()
    results.extend(_nearby_object("star", star, "nearby_star") for star in stars)

    return results

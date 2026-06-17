from fastapi import APIRouter, Query
from sqlalchemy import case, func, or_, select

from app.db.session import SessionLocal, get_engine
from app.models.black_hole import BlackHole
from app.models.galaxy import Galaxy
from app.models.planet import Planet
from app.models.star import Star
from app.schemas.search import SearchResult

router = APIRouter()


@router.get(
    "/search",
    response_model=list[SearchResult],
    summary="Search cosmos objects",
    description=(
        "Search galaxies, stars, planets, and black holes by name and description. "
        "Results are ordered by exact name matches, then partial name matches, then "
        "description matches."
    ),
    response_description="Ranked matching cosmos objects.",
)
def search(
    q: str = Query(..., min_length=1, description="Search text."),
    limit: int = Query(
        20,
        ge=1,
        le=100,
        description="Maximum results per entity type.",
    ),
):
    results = []
    normalized_query = q.casefold()

    models = [
        ("galaxy", Galaxy),
        ("star", Star),
        ("planet", Planet),
        ("black_hole", BlackHole),
    ]

    with SessionLocal(bind=get_engine()) as db:
        for entity_type, model in models:

            conditions = [model.name.ilike(f"%{q}%")]

            # Search description if column exists
            if hasattr(model, "description"):
                conditions.append(
                    model.description.ilike(f"%{q}%")
                )

            rank_expression = case(
                (func.lower(model.name) == normalized_query, 0),
                (model.name.ilike(f"%{q}%"), 1),
                else_=2,
            )

            query = (
                select(model)
                .where(or_(*conditions))
                .order_by(rank_expression, func.lower(model.name))
                .limit(limit)
            )

            rows = db.execute(query).scalars().all()

            for row in rows:
                name = row.name
                description = row.description
                name_matches = normalized_query in name.casefold()
                description_matches = bool(
                    description and normalized_query in description.casefold()
                )
                rank = 1 if name_matches else 2
                if name.casefold() == normalized_query:
                    rank = 0
                elif description_matches and not name_matches:
                    rank = 2

                results.append(
                    {
                        "id": str(row.id),
                        "entity_type": entity_type,
                        "name": name,
                        "description": description,
                        "distance_ly": getattr(row, "distance_ly", None),
                        "_rank": rank,
                    }
                )

    results.sort(key=lambda x: (x["_rank"], x["name"].casefold()))

    return [
        {key: value for key, value in result.items() if key != "_rank"}
        for result in results
    ]

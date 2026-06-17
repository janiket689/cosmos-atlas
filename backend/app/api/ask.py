import logging

import httpx
from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.api.objects import MODELS
from app.db.session import SessionLocal, get_engine
from app.models.black_hole import BlackHole
from app.models.planet import Planet
from app.models.star import Star
from app.schemas.ask import AskRequest, AskResponse

router = APIRouter(tags=["ask"])
logger = logging.getLogger(__name__)

ASK_MODEL = "gemma3:4b"
OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
CONTEXT_FIELDS = (
    "name",
    "description",
    "planet_type",
    "spectral_type",
    "galaxy_type",
    "black_hole_type",
    "mass_solar",
    "radius",
    "temperature",
    "distance_ly",
    "atmosphere",
    "diameter_ly",
    "redshift",
    "number_of_stars",
    "luminosity",
    "surface_temperature_k",
    "age_million_years",
    "orbital_period_days",
    "gravity_m_s2",
    "event_horizon_radius_km",
    "spin_parameter",
)
LOAD_OPTIONS = {
    "planet": [selectinload(Planet.star).selectinload(Star.galaxy)],
    "star": [selectinload(Star.galaxy)],
    "black_hole": [selectinload(BlackHole.galaxy)],
}


def _build_context(entity_type: str, obj) -> str:
    fields = ["Object data:", f"entity_type: {entity_type}", f"id: {obj.id}"]

    for field in CONTEXT_FIELDS:
        value = getattr(obj, field, None)
        if value is not None:
            fields.append(f"{field}: {value}")

    relationships = _build_relationship_context(entity_type, obj)
    if relationships:
        fields.append("")
        fields.append("Parent relationships:")
        fields.extend(relationships)

    return "\n".join(fields)


def _build_relationship_context(entity_type: str, obj) -> list[str]:
    if entity_type == "planet" and obj.star is not None:
        relationships = [_format_related_object("star", obj.star)]
        if obj.star.galaxy is not None:
            relationships.append(_format_related_object("galaxy", obj.star.galaxy))
        return relationships

    if entity_type == "star" and obj.galaxy is not None:
        return [_format_related_object("galaxy", obj.galaxy)]

    if entity_type == "black_hole" and obj.galaxy is not None:
        return [_format_related_object("galaxy", obj.galaxy)]

    return []


def _format_related_object(entity_type: str, obj) -> str:
    parts = [f"entity_type={entity_type}", f"name={obj.name}"]

    for field in CONTEXT_FIELDS:
        if field == "name":
            continue
        value = getattr(obj, field, None)
        if value is not None:
            parts.append(f"{field}={value}")

    return "- " + "; ".join(parts)


def _build_prompt(context: str, question: str) -> str:
    return (
        "You are an astrophysics expert answering user questions using the "
        "provided object data. "
        "Be concise, factual, and say when the context is insufficient.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}"
    )


@router.post(
    "/ask",
    response_model=AskResponse,
    summary="Ask about a cosmos object",
    description=(
        "Load one cosmos object, build a concise context from its stored fields, "
        "and answer a user question with Ollama."
    ),
    response_description="Generated answer for the requested cosmos object.",
)
def ask(request: AskRequest) -> AskResponse:
    model = MODELS.get(request.entity_type)

    if model is None:
        raise HTTPException(status_code=404, detail="Unknown entity")

    with SessionLocal(bind=get_engine()) as db:
        query = (
            select(model)
            .where(model.id == request.entity_id)
            .options(*LOAD_OPTIONS.get(request.entity_type, []))
        )
        obj = db.execute(query).scalars().first()

    if obj is None:
        raise HTTPException(status_code=404, detail="Object not found")

    context = _build_context(request.entity_type, obj)
    prompt = _build_prompt(context, request.question)

    try:
        response = httpx.post(
            OLLAMA_GENERATE_URL,
            json={
                "model": ASK_MODEL,
                "prompt": prompt,
                "stream": False,
            },
            timeout=60.0,
        )
        response.raise_for_status()
        payload = response.json()
    except httpx.ConnectError as exc:
        logger.exception("Ollama service is not reachable")
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Ollama is not running or is not reachable",
        ) from exc
    except httpx.HTTPStatusError as exc:
        logger.exception("Ollama HTTP request failed")
        detail = exc.response.text or str(exc)
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Ollama HTTP error: {detail}",
        ) from exc
    except httpx.HTTPError as exc:
        logger.exception("Ollama request failed")
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Ollama error: {str(exc)}",
        ) from exc
    except ValueError as exc:
        logger.exception("Ollama returned invalid JSON")
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Ollama returned an invalid response",
        ) from exc

    return AskResponse(
        answer=payload.get("response", ""),
        entity_name=obj.name,
        model=ASK_MODEL,
    )

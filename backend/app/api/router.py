from fastapi import APIRouter

from app.api.ask import router as ask_router
from app.api.health import router as health_router
from app.api.nearby import router as nearby_router
from app.api.objects import router as objects_router
from app.api.search import router as search_router

api_router = APIRouter()

api_router.include_router(health_router)
api_router.include_router(search_router)
api_router.include_router(objects_router)
api_router.include_router(ask_router)
api_router.include_router(nearby_router)

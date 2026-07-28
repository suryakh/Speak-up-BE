from fastapi import APIRouter

from app.api.health import router as health_router
from app.api.chat import router as chat_router
from app.api.course_graph import router as graph_router

router = APIRouter()

router.include_router(health_router)
router.include_router(chat_router)
router.include_router(graph_router)
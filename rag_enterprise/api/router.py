from fastapi import APIRouter

from rag_enterprise.api.routes.chat import router as root_chat
from rag_enterprise.api.routes.health import router as root_health
from rag_enterprise.api.routes.root import router as root_router

api_router = APIRouter()

api_router.include_router(root_router)
api_router.include_router(root_health)
api_router.include_router(root_chat)

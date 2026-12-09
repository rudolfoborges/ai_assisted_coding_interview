from fastapi import APIRouter

from . import health, messages

api_router = APIRouter(prefix="/api")
api_router.include_router(health.router)
api_router.include_router(messages.router)
# New slice? Add its router here.

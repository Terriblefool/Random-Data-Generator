import logging

from fastapi import APIRouter, Query

from src.servicesgenerator import generate_users

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1", tags=["generator"])


@router.get("/health")
def health():
    return {"status": "ok"}


@router.get("/generate/users")
def users(count: int = Query(1, ge=1, le=100)):
    logger.info("Generating %s users", count)
    return generate_users(count)
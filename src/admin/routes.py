import os

from fastapi import APIRouter

from src.admin.utils import get_container_info, DockerMetrics

router = APIRouter(prefix="/admin", tags=["admin"])


@router.post("/score")
async def score() -> DockerMetrics:
    return get_container_info()

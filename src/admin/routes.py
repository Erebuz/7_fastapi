from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["admin"])


@router.post("/score")
async def score() -> bool:
    return True

from fastapi import APIRouter, Depends

from src.db.main import UserResponse
from src.web_secury import get_current_user

router = APIRouter()


@router.get("/")
def index() -> str:
    return "Hello, diabetic!"


@router.get("/me", response_model_exclude_none=True)
async def me(user: UserResponse = Depends(get_current_user)) -> UserResponse:
    return user

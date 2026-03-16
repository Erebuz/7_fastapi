from fastapi import APIRouter, HTTPException

from src.auth.utils import check_psw
from src.auth.validation import UserRegistrationRequest, UserLoginRequest
from src.db.main import create_new_user, get_user_by_username

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
async def register(request: UserRegistrationRequest) -> bool:
    await create_new_user(request.username, request.password, 'user')

    return True


@router.post("/login")
async def login(request: UserLoginRequest):
    user = await get_user_by_username(request.username)

    if not user or not check_psw(request.password, user.password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    return True
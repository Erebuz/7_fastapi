import logging
from datetime import datetime

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.auth.utils import create_access_token, verify_psw
from src.auth.validation import UserLoginRequest, UserRegistrationRequest
from src.db.main import create_new_user, get_user_by_id, get_user_id_by_username
from src.logger import LoggingRoute

router = APIRouter(prefix="/auth", tags=["auth"], route_class=LoggingRoute)

logger = logging.getLogger(__name__)


class LoginResponse(BaseModel):
    token: str
    expired_at: datetime


@router.post("/register")
async def register(request: UserRegistrationRequest) -> bool:
    await create_new_user(request.username, request.password)

    return True


@router.post("/login")
async def login(request: UserLoginRequest) -> LoginResponse:
    user_id = await get_user_id_by_username(request.username)

    if not user_id:
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    user = await get_user_by_id(user_id, True)

    if not user or not user.password or not verify_psw(request.password, user.password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    token, expire = create_access_token(
        {"sub": user.id, "username": user.username, "role": user.role}
    )

    logger.info(f'Auth {user.role}, ID: {user.id}, "{user.username}"')

    return LoginResponse(token=token, expired_at=expire)

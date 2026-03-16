import logging

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from src.auth.utils import Role, decode_access_token
from src.db.main import UserResponse, get_user_by_id

security = HTTPBearer()

logger = logging.getLogger(__name__)

async def get_current_user(
    auth: HTTPAuthorizationCredentials = Depends(security),
) -> UserResponse:
    try:
        token = auth.credentials
        payload = decode_access_token(token)

        user_id = payload.get("sub", None)
        if user_id is None:
            raise ValueError("Invalid credentials")

    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = await get_user_by_id(user_id)

    return user


class RoleChecker:
    def __init__(self, allowed_roles: list[Role]):
        self.allowed_roles = allowed_roles

    def __call__(self, user: UserResponse = Depends(get_current_user)) -> UserResponse:
        if user.role not in self.allowed_roles:
            logger.error(f"User {user.id} is not allowed to access")
            raise HTTPException(status_code=403, detail="Forbidden")
        return user

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from src.auth.utils import decode_access_token
from src.db.main import UserResponse, get_user_by_id

security = HTTPBearer()


async def get_current_user(
    auth: HTTPAuthorizationCredentials = Depends(security),
) -> UserResponse:
    try:
        token = auth.credentials
        payload = decode_access_token(token)

        user_id = payload.get("sub", None)
        if user_id is None:
            raise ValueError('Invalid credentials')

    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = await get_user_by_id(user_id)

    return user

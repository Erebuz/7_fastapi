import dataclasses
import os
import uuid
from typing import Optional

from fastapi import HTTPException
from pydantic import BaseModel

from src.auth.utils import Role, hash_psw


@dataclasses.dataclass
class User:
    username: str
    password: str
    role: Role

    def __post_init__(self) -> None:
        self.password = hash_psw(self.password)


class UserResponse(BaseModel):
    id: str
    username: str
    role: Role
    password: Optional[str] = None


fake_user_db = {
    "1": User(username="admin", password="1234", role=Role.ADMIN),
    "2": User(username="user", password="1234", role=Role.USER),
}

fake_http_counter = {"counter": 0}

try:
    DEFAULT_ROLE = Role(os.getenv("DEFAULT_USER_ROLE", ""))
except ValueError:
    DEFAULT_ROLE = Role.USER


async def get_user_id_by_username(username: str) -> str | None:
    for user_id, user in fake_user_db.items():
        if user.username == username:
            return user_id
    return None


async def create_new_user(
    username: str, password: str, role: Role = DEFAULT_ROLE
) -> str:
    check_user = await get_user_id_by_username(username)
    if check_user:
        raise HTTPException(status_code=400, detail="Username already exists")

    user = User(username=username, password=password, role=role)
    new_id = uuid.uuid4().hex
    fake_user_db[new_id] = user

    return new_id


async def get_user_by_id(user_id: str, with_psw: bool = False) -> UserResponse:
    if user_id not in fake_user_db:
        raise HTTPException(status_code=404, detail="User not found")

    user_db = fake_user_db[user_id]

    user = UserResponse(
        id=user_id,
        role=user_db.role,
        username=user_db.username,
        password=user_db.password if with_psw else None,
    )

    return user


async def update_http_counter() -> None:
    fake_http_counter["counter"] += 1


async def get_http_counter() -> int:
    return fake_http_counter["counter"]

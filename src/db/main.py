import dataclasses
import uuid

from fastapi import HTTPException

from src.auth.utils import hash_psw


@dataclasses.dataclass
class User:
    username: str
    password: str
    role: str

    def __post_init__(self) -> None:
        self.password = hash_psw(self.password)

fake_user_db = {
    '1': User(username='admin',
              password='1234',
        role='admin'),
    '2': User(username='user',
              password='1234',
              role='user'),
}

async def get_user_by_username(username: str) -> User | None:
    for user in fake_user_db.values():
        if user.username == username:
            return user
    return None

async def create_new_user(username: str, password: str, role: str) -> str:
    check_user = await get_user_by_username(username)
    if check_user:
        raise HTTPException(status_code=400, detail='Username already exists')

    user = User(username=username, password=password, role=role)
    new_id = uuid.uuid4().hex
    fake_user_db[new_id] = user

    return new_id

async def get_user_by_id(user_id: str) -> User:
    if user_id not in fake_user_db:
        raise HTTPException(status_code=404, detail="User not found")

    return fake_user_db[user_id]


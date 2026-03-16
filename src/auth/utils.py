import os
from datetime import datetime, timedelta
from enum import StrEnum
from typing import Any

import bcrypt
import jwt

SECRET_KEY = os.getenv("AUTH_SECRET_KEY", "your-secret-key-very-secure")
ALGORITHM = os.getenv("AUTH_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("AUTH_EXPIRED", "30"))


class Role(StrEnum):
    ADMIN = "admin"
    USER = "user"


def hash_psw(password: str) -> str:
    pas = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pas, salt)
    return hashed.decode("utf-8")


def verify_psw(psw_1: str, psw_2: str) -> bool:
    return bcrypt.checkpw(psw_1.encode("utf-8"), psw_2.encode("utf-8"))


def create_access_token(data: dict[str, Any]) -> tuple[str, datetime]:
    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt, expire


def decode_access_token(token: str) -> dict[str, Any]:
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

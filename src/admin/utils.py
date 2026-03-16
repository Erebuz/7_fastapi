from pydantic import BaseModel

from src.db.main import get_http_counter


class AdminMetrics(BaseModel):
    http_counter: int


async def get_metrics() -> AdminMetrics:
    return AdminMetrics(http_counter=await get_http_counter())

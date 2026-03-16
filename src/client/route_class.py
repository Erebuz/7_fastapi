from typing import Any, Callable, Coroutine

from fastapi import Request, Response

from src.db.main import update_http_counter
from src.logger import LoggingRoute


class HttpCounterRoute(LoggingRoute):
    def get_route_handler(self) -> Callable[[Request], Coroutine[Any, Any, Response]]:
        original_route_handler = super().get_route_handler()

        async def custom_route_handler(request: Request) -> Response:
            response: Response = await original_route_handler(request)

            await update_http_counter()

            return response

        return custom_route_handler

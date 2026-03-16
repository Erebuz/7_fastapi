import logging
from typing import Any, Callable, Coroutine

from fastapi import Request, Response
from fastapi.routing import APIRoute

logger = logging.getLogger(__name__)


class LoggingRoute(APIRoute):
    def get_route_handler(self) -> Callable[[Request], Coroutine[Any, Any, Response]]:
        original_route_handler = super().get_route_handler()

        async def custom_route_handler(request: Request) -> Response:
            # Логируем тело запроса
            body = await request.body()
            logger.info(f"Request body: {body.decode('utf-8')}")

            response: Response = await original_route_handler(request)

            # Логируем тело ответа
            logger.info(f"Response body: {bytes(response.body).decode('utf-8')}")
            return response

        return custom_route_handler

import logging
from typing import Any, Callable, Coroutine

from fastapi import FastAPI, Request, Response
from fastapi.routing import APIRoute

from src.admin.routes import router as admin_router
from src.auth.routes import router as auth_router
from src.client.routes import router as client_router

logging.basicConfig(level=logging.INFO)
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


app = FastAPI()
app.router.route_class = LoggingRoute

app.include_router(auth_router)
app.include_router(client_router)
app.include_router(admin_router)


@app.get("/")
def index() -> str:
    return "Hello, diabetic!"


@app.get("/me")
async def me(request): ...

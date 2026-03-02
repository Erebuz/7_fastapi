import logging
from typing import Annotated, Any, Callable, Coroutine

from fastapi import FastAPI, Request, Response
from fastapi.params import Depends
from fastapi.routing import APIRoute
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from ai_model.main import predict as ai_predict
from src.validations import PredictRequest, PredictResponse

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

security = HTTPBasic()


@app.get("/")
def index() -> str:
    return "Hello, diabetic!"


@app.post("/predict")
def predict(
    predict_request: PredictRequest,
    _: Annotated[HTTPBasicCredentials, Depends(security)],
) -> PredictResponse:
    p = ai_predict(predict_request)
    return PredictResponse(predict=p)

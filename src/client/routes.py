from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from ai_model.main import predict as ai_predict
from src.client.validations import PredictRequest, PredictResponse

router = APIRouter(tags=["client"])

security = HTTPBasic()


@router.post("/predict")
def predict(
    predict_request: PredictRequest,
    _: Annotated[HTTPBasicCredentials, Depends(security)],
) -> PredictResponse:
    p = ai_predict(predict_request)
    return PredictResponse(predict=p)

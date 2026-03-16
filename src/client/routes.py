from fastapi import APIRouter, Depends

from ai_model.main import predict as ai_predict
from src.client.validations import PredictRequest, PredictResponse
from src.db.main import UserResponse
from src.web_secury import get_current_user

router = APIRouter(tags=["client"])


@router.post("/predict")
def predict(
    predict_request: PredictRequest, _: UserResponse = Depends(get_current_user)
) -> PredictResponse:
    p = ai_predict(predict_request)
    return PredictResponse(predict=p)

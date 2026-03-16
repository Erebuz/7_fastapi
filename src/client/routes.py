from fastapi import APIRouter, Depends

from ai_model.main import predict as ai_predict
from src.auth.utils import Role
from src.client.route_class import HttpCounterRoute
from src.client.validations import PredictRequest, PredictResponse
from src.db.main import UserResponse
from src.web_secury import RoleChecker

router = APIRouter(tags=["client"], route_class=HttpCounterRoute)

user_allow = RoleChecker([Role.ADMIN, Role.USER])


@router.post("/predict")
def predict(
    predict_request: PredictRequest, _: UserResponse = Depends(user_allow)
) -> PredictResponse:
    p = ai_predict(predict_request)
    return PredictResponse(predict=p)

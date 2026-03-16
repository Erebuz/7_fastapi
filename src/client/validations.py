from typing import Literal

from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    Pregnancies: int = Field(ge=0, lt=25)
    Glucose: int = Field(gt=0, lt=10)
    BMI: float = Field(gt=1, lt=200)
    Age: int = Field(ge=0, lt=200)


class PredictResponse(BaseModel):
    predict: Literal[0, 1]

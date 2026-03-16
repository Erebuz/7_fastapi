import logging
from typing import Literal

import numpy as np
from onnxruntime import InferenceSession

from src.client.validations import PredictRequest

logger = logging.getLogger(__name__)

# Загрузка модели
session = InferenceSession(
    "ai_model/diabetes_model.onnx", providers=["CPUExecutionProvider"]
)


def predict(request: PredictRequest) -> Literal[0, 1]:
    data_arr = [request.Pregnancies, request.Glucose, request.BMI, request.Age]
    data_np = np.array([data_arr], dtype=np.float32)

    input_name = session.get_inputs()[0].name

    try:
        result = session.run(None, {input_name: data_np})
    except Exception as e:
        logger.exception(f'AI model error {e}')
        raise e

    return 1 if result[0][0] > 0.5 else 0

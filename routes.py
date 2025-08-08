# API routes placeholder
from fastapi import APIRouter
import numpy as np
import tensorflow as tf
from pydantic import BaseModel

model = tf.keras.models.load_model("backend/models/risk_model.h5")

router = APIRouter()

class PatientData(BaseModel):
    age: int
    bmi: float
    blood_pressure: float
    glucose: float
    insulin: float

@router.post("/predict")
def predict(data: PatientData):
    input_array = np.array([[data.age, data.bmi, data.blood_pressure, data.glucose, data.insulin]])
    prediction = model.predict(input_array)
    return {"risk_score": float(prediction[0][0])}

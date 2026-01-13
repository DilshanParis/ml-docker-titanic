from fastapi import FastAPI
import joblib
import pandas as pd
from pathlib import Path
import os
from app.schemas import TitanicInput
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


app = FastAPI(title="Titanic Survival Prediction API")

MODEL_PATH = Path(os.getenv("MODEL_PATH", "models/model.joblib"))

@app.on_event("startup")
def load_model():
    global model
    logger.info(f"Loading model from {MODEL_PATH}")
    model = joblib.load(MODEL_PATH)
    logger.info("Model loaded successfully")


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/predict")
def predict(input_data: TitanicInput):
    logger.info(f"Prediction request received: {input_data.dict()}")

    data = pd.DataFrame([input_data.dict()])
    prediction = model.predict(data)[0]
    probability = model.predict_proba(data)[0][1]

    return {
        "survived": int(prediction),
        "survival_probability": float(probability),
    }


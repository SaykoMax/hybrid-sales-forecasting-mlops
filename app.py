from fastapi import FastAPI, HTTPException
import numpy as np
import joblib
from tensorflow.keras.models import load_model
from pydantic import BaseModel
import logging
import time

# Setup logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app = FastAPI()

# Load model and scaler
model = load_model("model/hybrid_lstm_model.h5")
scaler = joblib.load("model/scaler.save")

class InputData(BaseModel):
    data: list  # 30 timesteps of [sales, sentiment]

@app.post("/predict")
def predict(input_data: InputData):
    start_time = time.time()

    try:
        arr = np.array(input_data.data)

        if arr.shape != (30, 2):
            raise ValueError("Input must be 30 timesteps with 2 features")

        arr = arr.reshape(1, 30, 2)

        prediction = model.predict(arr)
        result = float(prediction[0][0])

        latency = time.time() - start_time
        logging.info(f"Prediction success | Latency: {latency:.4f}s")

        return {
            "predicted_sales": result,
            "latency_seconds": latency
        }

    except Exception as e:
        logging.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/health")
def health():
    return {"status": "API running"}

@app.get("/metrics")
def metrics():
    return {"message": "Monitoring endpoint active"}
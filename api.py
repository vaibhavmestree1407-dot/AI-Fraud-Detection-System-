from fastapi import FastAPI
import joblib
import numpy as np
from pydantic import BaseModel

app = FastAPI(title="AI Fraud Detection API")

# Load model and scaler
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

# Request body structure
class Transaction(BaseModel):
    amount: float

@app.get("/")
def home():
    return {"message": "AI Fraud Detection API Running"}

@app.post("/predict")
def predict_fraud(data: Transaction):

    sample = np.zeros((1, 30))
    sample[0][0] = data.amount

    sample = scaler.transform(sample)

    prediction = model.predict(sample)[0]
    prob = model.predict_proba(sample)[0][1]

    return {
        "fraud_prediction": int(prediction),
        "fraud_probability": float(prob),
        "risk_level": (
            "Low" if prob < 0.3 else
            "Medium" if prob < 0.7 else
            "High"
        )
    }

from fastapi import Header, HTTPException

API_KEY = "mysecurekey123"

@app.post("/predict")
def predict_fraud(data: Transaction, x_api_key: str = Header(None)):

    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")


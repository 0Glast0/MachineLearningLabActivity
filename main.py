from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI(title="BROTHERS Housing API")

# Load the saved model pipeline
model = joblib.load("rf_model.joblib")

# Define the exact inputs the API expects from a user
class HouseFeatures(BaseModel):
    city: str
    area: float
    rooms: float
    bathroom: float
    parking_spaces: float
    floor: str
    animal: str
    furniture: str
    hoa: float

@app.get("/")
def home():
    return {"message": "API is running! Go to http://127.0.0.1:8000/docs to test the API visually."}

@app.post("/predict")
def predict_price(house: HouseFeatures):
    # Convert the JSON input into a Pandas DataFrame
    df = pd.DataFrame([house.model_dump()])
    
    # Make the prediction
    prediction = model.predict(df)
    
    # Return the predicted real-world price
    return {"predicted_total_price_BRL": round(float(prediction[0]), 2)}
from fastapi import FastAPI
from model import load_artifacts,predict_price
from schema import CarFeatures, CarPricePredictionResponse

app = FastAPI(title="Car Price Prediction API", description="This is a sample FastAPI application.", version="1.0.0")

@app.on_event("startup")
async def startup_event():
    load_artifacts()


@app.post("/predict", response_model=CarPricePredictionResponse)
async def predict_car_price(car_features: CarFeatures):
    predicted_price = predict_price(car_features.dict())
    return CarPricePredictionResponse(predicted_price=predicted_price)


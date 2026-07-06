from fastapi import FastAPI
from model import load_artifacts,predict_price
from schema import CarFeatures, CarPricePredictionResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Car Price Prediction API", description="This is a sample FastAPI application.", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later you can restrict to your streamlit domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    load_artifacts()


@app.post("/predict", response_model=CarPricePredictionResponse)
async def predict_car_price(car_features: CarFeatures):
    predicted_price = predict_price(car_features.dict())
    return CarPricePredictionResponse(predicted_price=predicted_price)


from pydantic import BaseModel, Field
from enum import Enum

class SellerType(str, Enum):
    Individual = "Individual"
    Dealer = "Dealer"

class TransmissionType(str, Enum):
    Manual = "Manual"
    Automatic = "Automatic"

class FuelType(str, Enum):
    Petrol = "Petrol"
    Diesel = "Diesel"
    CNG = "CNG"        

class CarFeatures(BaseModel):
    Car_Name: str = Field(..., description="Name of the car")
    Year: int = Field(..., description="Year of the car")
    Present_Price: float = Field(..., description="Present price of the car in lakhs")
    Kms_Driven: int = Field(..., description="Kilometers driven by the car")
    Fuel_Type: FuelType
    Seller_Type: SellerType
    Transmission: TransmissionType
    Owner: int = Field(..., description="Owner type of the car (First/Second/Third)")

class CarPricePredictionResponse(BaseModel):
    predicted_price: float = Field(..., description="Predicted price of the car in lakhs")
        
    
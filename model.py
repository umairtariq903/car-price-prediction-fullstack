from pathlib import Path
import pandas as pd
import joblib

current_dir = Path(__file__).parent
model_path = Path(__file__).parent / "random_forest_model.pkl"
columns_path = Path(__file__).parent / "feature_columns.pkl"

def load_artifacts():
    global model
    global columns
    model = joblib.load(model_path)
    columns = joblib.load(columns_path)

def preprocess_input(data: dict) -> pd.DataFrame:
    df = pd.DataFrame([data])
    categorical_columns = ['Fuel_Type', 'Seller_Type', 'Transmission','Owner','Car_Name']
    df_encoded = pd.get_dummies(df, columns=categorical_columns, drop_first=True)
    for col in columns:
        if col not in df_encoded.columns:
            df_encoded[col] = 0        
    return df_encoded[columns]

def predict_price(data: dict) -> float:
    df = preprocess_input(data)
    predicted_price = model.predict(df)[0]
    return predicted_price    

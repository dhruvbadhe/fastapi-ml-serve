import joblib
import pandas as pd
import numpy as np

saved_model = joblib.load('model.joblib')
print("model loaded")

FEATURES = [
    'longitude',
    'latitude',
    'housing_median_age',
    'total_rooms',
    'total_bedrooms',
    'population',
    'households',
    'median_income'
]

def make_prediction(data: dict) -> float:
    # Convert single dictionary into a DataFrame with expected feature columns
    df = pd.DataFrame([data])[FEATURES]
    return saved_model.predict(df)[0]
    


def make_batch_prediction(data: list[dict]) -> np.array:
    # Convert list of dictionaries into a DataFrame with expected feature columns
    df = pd.DataFrame(data)[FEATURES]
    return saved_model.predict(df)
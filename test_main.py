from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_index():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the ML Prediction API"}

def test_prediction():
    payload = {
        "longitude": -122.23,
        "latitude": 37.88,
        "housing_median_age": 41,
        "total_rooms": 880,
        "total_bedrooms": 129,
        "population": 322,
        "households": 126,
        "median_income": 8.3252
    }
    response = client.post("/prediction", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "predicted_price" in data
    assert isinstance(data["predicted_price"], float)

def test_batch_prediction():
    payload = [
        {
            "longitude": -122.23,
            "latitude": 37.88,
            "housing_median_age": 41,
            "total_rooms": 880,
            "total_bedrooms": 129,
            "population": 322,
            "households": 126,
            "median_income": 8.3252
        },
        {
            "longitude": -122.22,
            "latitude": 37.86,
            "housing_median_age": 21,
            "total_rooms": 7099,
            "total_bedrooms": 1106,
            "population": 2401,
            "households": 1138,
            "median_income": 8.3014
        }
    ]
    response = client.post("/batch_prediction", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2
    for item in data:
        assert "predicted_price" in item
        assert isinstance(item["predicted_price"], float)

def test_prediction_invalid_input():
    # median_income is negative, which fails Pydantic's gt=0 validation
    payload = {
        "longitude": -122.23,
        "latitude": 37.88,
        "housing_median_age": 41,
        "total_rooms": 880,
        "total_bedrooms": 129,
        "population": 322,
        "households": 126,
        "median_income": -1.5
    }
    response = client.post("/prediction", json=payload)
    assert response.status_code == 422

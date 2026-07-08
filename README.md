# 🏡 California Housing Price Predictor

> **🚀 My First Machine Learning Model Served with FastAPI**

Welcome! This repository contains my very first Machine Learning model deployed as a high-performance REST API using **FastAPI**. 

This project trains a **Linear Regression** model on the classic California Housing dataset to predict median house prices based on geographical and demographic features (such as location, income, age of the house, and rooms).

---

## 🛠️ Tech Stack

This project is built using a modern Python-based data science and web development stack:

*   **API Framework:** [FastAPI](https://fastapi.tiangolo.com/) – For building high-performance, easy-to-use REST APIs with automatic OpenAPI documentation.
*   **Web Server:** [Uvicorn](https://www.uvicorn.org/) – A lightning-fast ASGI server implementation for Python.
*   **Machine Learning:** [Scikit-Learn](https://scikit-learn.org/) – Used to build, train, and evaluate the Linear Regression model.
*   **Data Manipulation:** [Pandas](https://pandas.pydata.org/) & [NumPy](https://numpy.org/) – For reading, processing, and formatting tabular data.
*   **Validation:** [Pydantic](https://docs.pydantic.dev/) – Ensures strict type validation and correctness of incoming API payloads.
*   **Serialization:** [Joblib](https://joblib.readthedocs.io/) – For exporting and importing the trained machine learning model.
*   **Testing:** [Pytest](https://docs.pytest.org/) & [HTTPX](https://www.python-httpx.org/) – For automated unit and integration tests.

---

## 📂 Project Structure

Here is an overview of the project structure:

```bash
├── housing.csv          # California housing dataset
├── train.py            # Script to train and save the ML model
├── model.joblib         # Trained & serialized scikit-learn model
├── predict.py           # Helper logic to format features and make predictions
├── schemas.py           # Pydantic models defining API inputs and outputs
├── main.py              # FastAPI application and route endpoints
├── test_main.py         # Automated API endpoint test suite
├── requirements.txt     # Project Python dependencies
└── .gitignore           # Standard git ignore file
```

---

## 🚀 Getting Started

Follow these steps to set up and run the project locally.

### 1. Prerequisites & Installation

Clone this repository, then create and activate a virtual environment:

```bash
# Create a virtual environment
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required dependencies
pip install -r requirements.txt
```

### 2. Training the Model (Optional)

The pre-trained model is already saved as `model.joblib`. If you wish to retrain it using the `housing.csv` dataset, simply run:

```bash
python train.py
```

### 3. Running the FastAPI Server

Start the local development server using `uvicorn`:

```bash
uvicorn main:app --reload
```

The API will now be running at `http://127.0.0.1:8000`.

*   **Interactive API Docs (Swagger UI):** Access [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to test endpoints directly from your browser.
*   **Alternative Docs (ReDoc):** Access [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc).

---

## 🔌 API Endpoints & Usage

### 1. Welcome Endpoint
*   **Route:** `GET /`
*   **Description:** Health check and welcome message.
*   **Response:**
    ```json
    {
      "message": "Welcome to the ML Prediction API"
    }
    ```

### 2. Single Prediction Endpoint
*   **Route:** `POST /prediction`
*   **Description:** Predicts the median house value for a single location.
*   **Request Payload Example:**
    ```bash
    curl -X 'POST' \
      'http://127.0.0.1:8000/prediction' \
      -H 'Content-Type: application/json' \
      -d '{
      "longitude": -122.23,
      "latitude": 37.88,
      "housing_median_age": 41,
      "total_rooms": 880,
      "total_bedrooms": 129,
      "population": 322,
      "households": 126,
      "median_income": 8.3252
    }'
    ```
*   **Response Example:**
    ```json
    {
      "predicted_price": 413345.54
    }
    ```

### 3. Batch Prediction Endpoint
*   **Route:** `POST /batch_prediction`
*   **Description:** Predicts median house values for a list of locations.
*   **Request Payload Example:**
    ```bash
    curl -X 'POST' \
      'http://127.0.0.1:8000/batch_prediction' \
      -H 'Content-Type: application/json' \
      -d '[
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
    ]'
    ```
*   **Response Example:**
    ```json
    [
      {
        "predicted_price": 413345.54
      },
      {
        "predicted_price": 421389.28
      }
    ]
    ```

---

## 🧪 Running Tests

To verify that the application and ML model inference run correctly, execute:

```bash
pytest test_main.py
```

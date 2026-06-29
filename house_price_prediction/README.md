# House Price Prediction System

A beginner-friendly house price prediction system using regression, SQL storage, and a FastAPI prediction service.

## Features
- Data Ingestion from CSV to SQLite
- Model Training (Linear Regression)
- Model Serving via REST API
- Database storage for predictions

## Setup
1. `pip install -r requirements.txt`
2. Run `python src/data_ingestion.py`
3. Run `python src/model_training.py`
4. Run `uvicorn api.app:app --reload`

## API Endpoints
- POST /predict - Predict house price
- GET /predictions - View past predictions

## Project Structure
```
house_price_prediction/
├── data/
│   └── house_prices.csv
├── models/
│   └── model.joblib
├── src/
│   ├── data_ingestion.py
│   ├── model_training.py
│   └── database.py
├── api/
│   └── app.py
├── requirements.txt
└── README.md
```
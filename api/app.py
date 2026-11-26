from pathlib import Path
from typing import Literal

import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel

# Menentukan folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Memuat model final
MODEL_PATH = BASE_DIR / "models" / "08_final_model.joblib"

final_model = joblib.load(MODEL_PATH)

model = final_model["model"]
preprocessor = final_model["preprocessor"]

# Membuat aplikasi FastAPI
app = FastAPI(
    title="API Prediksi Suhu Balige",
    description="API untuk memprediksi suhu satu jam ke depan.",
    version="1.0.0"
)

# Format input prediksi
class PredictionInput(BaseModel):
    temperature_2m: float
    relative_humidity_2m: float
    precipitation: float
    wind_speed_10m: float
    cloud_cover: float
    surface_pressure: float
    hour: int
    day_of_week: int
    month: int
    temperature_lag_1h: float
    temp_delta_from_lag: float
    temp_rolling_mean_3h: float
    humidity_wind_interaction: float
    hour_sin: float
    hour_cos: float
    is_night: int
    is_wet_hour: int
    humidity_category: Literal["rendah", "sedang", "tinggi"]

# Endpoint halaman utama
@app.get("/")
def home():
    return {
        "message": "API Prediksi Suhu Balige berhasil dijalankan"
    }

# Endpoint prediksi suhu
@app.post("/predict")
def predict_temperature(data: PredictionInput):
    input_data = pd.DataFrame([data.model_dump()])

    input_data = input_data[preprocessor.feature_names_in_]

    processed_data = preprocessor.transform(input_data)

    prediction = model.predict(processed_data)

    return {
        "predicted_temperature": round(float(prediction[0]), 4),
        "unit": "Celsius",
        "prediction_period": "1 hour ahead"
    }

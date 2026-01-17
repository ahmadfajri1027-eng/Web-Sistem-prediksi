from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np

# Load model dan encoder
model = joblib.load('heart_disease_model.pkl')
le = joblib.load('label_encoder.pkl')

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class HeartData(BaseModel):
    age: float
    sex: float
    cp_type: float
    bp: float
    cholesterol: float
    fbs: float
    ekg: float
    max_hr: float
    exercise_angina: float
    st_depression: float
    slope_st: float
    vessels_fluro: float
    thallium: float

@app.post("/predict")
def predict_heart_disease(data: HeartData):
    # Susun data sesuai urutan fitur saat training
    input_features = np.array([[
        data.age, data.sex, data.cp_type, data.bp, data.cholesterol,
        data.fbs, data.ekg, data.max_hr, data.exercise_angina,
        data.st_depression, data.slope_st, data.vessels_fluro, data.thallium
    ]])
    
    # Prediksi Label (Presence/Absence)
    prediction_numeric = model.predict(input_features)[0]
    result = le.inverse_transform([prediction_numeric])[0]
    
    # Prediksi Probabilitas untuk Skor Risiko (PENTING: Agar tidak undefined)
    probabilities = model.predict_proba(input_features)[0]
    # Ambil probabilitas untuk kategori 'Presence' (index 1 jika Absence=0)
    presence_idx = np.where(le.classes_ == 'Presence')[0][0]
    risk_score = round(probabilities[presence_idx] * 100, 2)
    
    return {
        "prediction": result,
        "probability": risk_score
    }
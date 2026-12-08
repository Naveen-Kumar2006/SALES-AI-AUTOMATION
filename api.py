from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import pandas as pd
from pathlib import Path

from src.email_alert import send_lead_alert
from src.whatsapp_msg import send_lead_via_whatsapp

# Initialize FastAPI
app = FastAPI(title="Sales Automation AI")

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Model paths
MODEL_PATH = BASE_DIR / "models" / "sales_lead_model.pkl"
LABEL_ENCODER_PATH = BASE_DIR / "models" / "label_encoder.pkl"

# Load trained model and label encoder
model = joblib.load(MODEL_PATH)
label_encoder = joblib.load(LABEL_ENCODER_PATH)


# Input schema
class LeadRequest(BaseModel):
    Industry: str
    Company_Size: int
    Website_Visits: int
    Emails_Opened: int
    Demo: str
    Budget: float


@app.get("/")
def home():
    return {
        "message": "Sales Automation AI API is running"
    }


@app.post("/predict")
def predict_lead(lead: LeadRequest):

    # Prepare input data
    data = pd.DataFrame([
        {
            "Industry": lead.Industry,
            "Company Size": lead.Company_Size,
            "Website Visits": lead.Website_Visits,
            "Emails Opened": lead.Emails_Opened,
            "Demo": lead.Demo,
            "Budget": lead.Budget
        }
    ])

    # Predict lead category
    try:
        prediction = model.predict(data)
        result = label_encoder.inverse_transform(prediction)[0]

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )

    # Prepare lead details
    lead_details = {
        "Industry": lead.Industry,
        "Company Size": lead.Company_Size,
        "Website Visits": lead.Website_Visits,
        "Emails Opened": lead.Emails_Opened,
        "Demo": lead.Demo,
        "Budget": lead.Budget
    }

    # Email notification
    email_status = "Not sent"

    try:
        email_status = send_lead_alert(lead_details, result)

    except Exception as e:
        email_status = f"Failed: {str(e)}"

    # WhatsApp notification
    whatsapp_status = "Not sent"

    try:
        whatsapp_status = send_lead_via_whatsapp(
            lead_details,
            result
        )

    except Exception as e:
        whatsapp_status = f"Failed: {str(e)}"

    # API response
    return {
        "prediction": result,
        "email_status": email_status,
        "whatsapp_status": whatsapp_status
    }
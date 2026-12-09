# 🚀 Sales AI Automation

An ML-powered sales lead qualification demo that uses **XGBoost** to classify potential customers into **HOT, WARM, and COLD** categories based on their details and engagement.

The project integrates **FastAPI** for real-time predictions and automated email notifications to help sales teams prioritize potential customers.

## ✨ Features

- AI-based lead classification using XGBoost.
- HOT, WARM, and COLD lead prediction.
- REST API integration using FastAPI.
- Streamlit front end for qualifying leads and reviewing follow-up priorities.
- Automated email alerts for HOT leads.
- Recommended sales follow-up actions.

## 📁 Project structure

```text
.
├── .streamlit/
│   └── config.toml
├── data/
│   └── lead_training_data_100.csv
├── models/
│   ├── label_encoder.pkl
│   └── sales_lead_model.pkl
├── notebooks/
│   └── eda.ipynb
├── src/
│   ├── email_alert.py
│   ├── predict.py
│   └── train_model.py
├── api.py
├── streamlit_app.py
├── requirements.txt
└── README.md
```

## 🚀 Run the app locally

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the prediction API in one terminal:

```bash
uvicorn api:app --reload
```

Start the front end in a second terminal:

```bash
streamlit run streamlit_app.py
```

Open the local URL printed by Streamlit. The front end connects to
`http://127.0.0.1:8000` by default; change the FastAPI base URL in the sidebar
if the API is running elsewhere.

Submitting a lead calls the existing `/predict` endpoint, which attempts to
send an email notification. Configure the required email values in `.env`
before using this flow. Keep `.env` private and never commit credentials.

## 🧠 Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 85% |
| HOT Recall | 100% |

## 🛠️ Tech Stack

Python • XGBoost • Scikit-learn • Pandas • FastAPI • SMTP

## 🔄 Workflow

```text
Sales Lead Data
       ↓
Data Preprocessing
       ↓
XGBoost Model
       ↓
Lead Classification
       ↓
HOT / WARM / COLD
       ↓
Email Alert
       ↓
Sales Team
```

## 📧 Notification Demo

When a HOT lead is identified, the system sends an automated notification to the sales team containing:

- Lead information
- Predicted category
- Priority level
- Recommended follow-up action

## ⚠️ Project Scope

This project is developed **for learning and demonstration purposes only** to showcase Machine Learning, REST API integration, and email notifications. It is not a production-ready sales platform.

## 👨‍💻 Author

**Naveen Kumar T**

B.Tech – Artificial Intelligence and Data Science

GitHub: [Naveen-Kumar2006](https://github.com/Naveen-Kumar2006)

---

⭐ If you find this project interesting, consider giving it a star!
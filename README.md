# 🌍 Smart Air Quality Monitoring Dashboard (Flask + ML)

A web-based dashboard built using **Flask, Machine Learning and Chart.js** to monitor and analyze air quality levels of Indian cities.  
Users can input pollution values, view interactive charts, and compare air quality between two cities.

---

## 🚀 Features

- ✅ Predicts air quality status using ML model (Anomaly Detection)
- 📊 Interactive graphs (Bar, Pie, Line)
- 🏙 City auto-fill for quick testing
- 🔍 Compare air quality between two cities
- 🚨 Pollution alert system with precautions
- 🎨 Clean and responsive UI using Bootstrap

---

## 🛠 Tech Stack

- **Frontend:** HTML, CSS, Bootstrap, Chart.js
- **Backend:** Python, Flask
- **Machine Learning:** PyCaret Anomaly Detection
- **Model:** Trained anomaly detection model (.pkl)

---

## ▶️ How to Run Locally

### 1. Clone Repository
```bash
git clone https://github.com/anu2003-ak/air-quality-dashboard-flask.git
cd air-quality-dashboard-flask
pip install flask pycaret joblib pandas
python app.py
http://127.0.0.1:5000

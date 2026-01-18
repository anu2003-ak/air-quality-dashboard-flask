from flask import Flask, render_template, request
import pandas as pd
from pycaret.anomaly import load_model, predict_model

app = Flask(__name__)

model = load_model("air_quality_anomaly_model")

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    status = None

    pm25 = pm10 = no2 = co = temp = hum = None

    if request.method == "POST":
        pm25 = float(request.form["pm25"])
        pm10 = float(request.form["pm10"])
        no2 = float(request.form["no2"])
        co = float(request.form["co"])
        temp = float(request.form["temp"])
        hum = float(request.form["hum"])

        data = pd.DataFrame(
            [[pm25, pm10, no2, co, temp, hum]],
            columns=["PM2_5", "PM10", "NO2", "CO", "Temperature", "Humidity"]
        )

        pred = predict_model(model, data=data)

        if pred["Anomaly"][0] == 1:
            result = "⚠️ Poor Air Quality Detected"
            status = "danger"
        else:
            result = "✅ Air Quality is Normal"
            status = "success"

    return render_template(
        "index.html",
        result=result,
        status=status,
        pm25=pm25, pm10=pm10, no2=no2,
        co=co, temp=temp, hum=hum
    )

if __name__ == "__main__":
    app.run(debug=True)

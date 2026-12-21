import os
import joblib
import numpy as np
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Load serialized model artifacts
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(BASE_DIR, "best_energy_model.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR, "energy_scaler.pkl"))
feature_names = joblib.load(os.path.join(BASE_DIR, "energy_features.pkl"))


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html", page="home")


@app.route("/predict", methods=["GET", "POST"])
def predict():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            # Collect the 8 engineered features from the form
            input_data = {
                "Hour": int(request.form["Hour"]),
                "Day": int(request.form["Day"]),
                "Month": int(request.form["Month"]),
                "DayOfWeek": int(request.form["DayOfWeek"]),
                "IsWeekend": int(request.form["IsWeekend"]),
                "Lag_1": float(request.form["Lag_1"]),
                "Lag_24": float(request.form["Lag_24"]),
                "Rolling_Mean_24": float(request.form["Rolling_Mean_24"]),
            }

            # Arrange in the exact saved feature order
            input_df = pd.DataFrame([input_data])[feature_names]

            # Apply saved scaler and predict
            scaled_features = scaler.transform(input_df)
            pred_value = model.predict(scaled_features)[0]
            prediction = round(float(pred_value), 2)

        except Exception as e:
            error = f"Invalid input: {e}"

    return render_template(
        "index.html", page="predict", prediction=prediction, error=error
    )


@app.route("/analytics", methods=["GET"])
def analytics():
    # Summary KPIs & hourly/monthly trends from the UCI dataset analysis
    summary = {
        "total_energy": "37652.8 kWh",
        "avg_energy": "1.09 kWh",
        "max_energy": "6.56 kWh",
    }
    hourly_labels = list(range(24))
    hourly_values = [
        0.66, 0.54, 0.48, 0.45, 0.45, 0.46, 0.79, 1.50,
        1.45, 1.33, 1.26, 1.24, 1.20, 1.14, 1.08, 1.00,
        0.95, 1.06, 1.32, 1.73, 1.89, 1.87, 1.41, 0.91
    ]
    monthly_labels = [str(m) for m in range(1, 13)]
    monthly_values = [
        4380, 3520, 3650, 2980, 3060, 2610,
        2080, 1730, 2850, 3410, 3590, 3792
    ]

    return render_template(
        "index.html",
        page="analytics",
        summary=summary,
        hourly_labels=hourly_labels,
        hourly_values=hourly_values,
        monthly_labels=monthly_labels,
        monthly_values=monthly_values,
    )


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
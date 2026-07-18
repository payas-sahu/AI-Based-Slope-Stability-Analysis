# ==========================================================
# prediction.py
# AI-Based Slope Stability Analysis Platform
# ==========================================================

import pandas as pd
import joblib

# ----------------------------------------------------------
# Load Models
# ----------------------------------------------------------

regression_model = joblib.load("models/best_regression_model.pkl")
classification_model = joblib.load("models/best_classifier_model.pkl")

# ----------------------------------------------------------
# Load Encoders
# ----------------------------------------------------------

rainfall_encoder = joblib.load("models/rainfall_encoder.pkl")
stability_encoder = joblib.load("models/stability_encoder.pkl")

# ----------------------------------------------------------
# Prediction Function
# ----------------------------------------------------------

def predict_slope(
    height,
    slope_angle,
    cohesion,
    friction_angle,
    unit_weight,
    water_table,
    rainfall,
    seismic
):

    rainfall_encoded = rainfall_encoder.transform([rainfall])[0]

    input_data = pd.DataFrame({

        "Height":[height],
        "Slope_Angle":[slope_angle],
        "Cohesion":[cohesion],
        "Friction_Angle":[friction_angle],
        "Unit_Weight":[unit_weight],
        "Water_Table":[water_table],
        "Rainfall":[rainfall_encoded],
        "Seismic":[seismic]

    })

    # ---------------- Regression ----------------

    fos = regression_model.predict(input_data)[0]

    # ---------------- Classification ----------------

    prediction = classification_model.predict(input_data)[0]

    stability = stability_encoder.inverse_transform([prediction])[0]

    # ---------------- Confidence ----------------

    probabilities = classification_model.predict_proba(input_data)[0]

    confidence = max(probabilities) * 100

    # ---------------- Regression Status ----------------

    if fos >= 1.5:
        regression_status = "Stable"
    else:
        regression_status = "Unstable"

    # ---------------- Consistency ----------------

    consistency = (regression_status == stability)

    return (
        round(fos,2),
        stability,
        round(confidence,2),
        regression_status,
        consistency
    )
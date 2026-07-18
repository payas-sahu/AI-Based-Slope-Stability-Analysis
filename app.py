# ==========================================================
# AI-Based Slope Stability Analysis Platform
# app.py
# ==========================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from report_generator import generate_report

from prediction import predict_slope
from recommendation import get_recommendation
# ==========================================================
# Session State
# ==========================================================

if "history" not in st.session_state:
    st.session_state.history = []

# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title="AI Based Slope Stability Analysis",
    page_icon="⛰️",
    layout="wide"
)

# ----------------------------------------------------------
# Title
# ----------------------------------------------------------

st.title("⛰️ AI-Based Slope Stability Analysis Platform")

st.markdown("""
Predict the **Factor of Safety (FoS)** and determine whether a slope is
**Stable** or **Unstable** using Machine Learning.

This project combines:

- Random Forest Regression
- Random Forest Classification
- Engineering Recommendations
- Risk Assessment
""")

st.divider()

# ----------------------------------------------------------
# Sidebar
# ----------------------------------------------------------

with st.sidebar:

    st.header("📋 Project Details")

    st.write("**Developer:** Payaswini Sahu")
    st.write("**Institute:** NIT Rourkela")
    st.write("**Department:** Civil Engineering")

    st.divider()

    st.subheader("Models")

    st.write("Regression : Random Forest")
    st.write("Classification : Random Forest")

    st.divider()
    st.info(
        "Educational AI project for "
        "Slope Stability Analysis."
    )

# ----------------------------------------------------------
# User Inputs
# ----------------------------------------------------------

st.header("📝 Input Parameters")

left, right = st.columns(2)

with left:

    height = st.number_input(
        "Height (m)",
        1.0,
        100.0,
        30.0
    )

    slope_angle = st.number_input(
        "Slope Angle (°)",
        5.0,
        90.0,
        35.0
    )

    cohesion = st.number_input(
        "Cohesion (kPa)",
        0.0,
        200.0,
        25.0
    )

    friction_angle = st.number_input(
        "Friction Angle (°)",
        5.0,
        60.0,
        35.0
    )

with right:

    unit_weight = st.number_input(
        "Unit Weight (kN/m³)",
        10.0,
        30.0,
        18.0
    )

    water_table = st.number_input(
        "Water Table (m)",
        0.0,
        50.0,
        5.0
    )

    rainfall = st.selectbox(
        "Rainfall",
        [
            "Low",
            "Medium",
            "High"
        ]
    )

    seismic = st.slider(
        "Seismic Coefficient",
        0.0,
        1.0,
        0.20,
        0.01
    )

st.divider()

predict = st.button(
    "🚀 Predict Slope Stability",
    use_container_width=True
)

# ----------------------------------------------------------
# Prediction
# ----------------------------------------------------------

if predict:

    try:

        fos, stability, confidence, regression_status, consistency = predict_slope(
            height,
            slope_angle,
            cohesion,
            friction_angle,
            unit_weight,
            water_table,
            rainfall,
            seismic
        )


        risk_level, recommendations = get_recommendation(fos)

        # ----------------------------------------------------------
        # Save Prediction History
        # ----------------------------------------------------------

        st.session_state.history.append({

            "Height": height,

            "Slope Angle": slope_angle,

            "FoS": round(fos, 2),

            "Prediction": stability,

            "Confidence": round(confidence, 2)

        })

        st.header("📊 Prediction Results")

        c1, c2 = st.columns(2)

        with c1:
            st.metric(
                "Factor of Safety",
                f"{fos:.2f}"
            )

        with c2:
            st.metric(
                "AI Prediction",
                stability
            )

        c3, c4 = st.columns(2)

        with c3:
            st.metric(
                "Confidence",
                f"{confidence:.2f}%"
            )

        with c4:
            st.metric(
                "Risk Level",
                risk_level
            )

        st.divider()

        st.subheader("🤖 Model Validation")

        v1, v2 = st.columns(2)

        with v1:
            st.write(
                "**Regression Model:**",
                regression_status
            )

        with v2:

            if consistency:
                st.success("✔ Both models agree.")
            else:
                st.warning("⚠ Models disagree.")

        st.divider()

        if stability.lower() == "stable":
            st.success("✅ The slope is predicted to be STABLE.")
        else:
            st.error("❌ The slope is predicted to be UNSTABLE.")

        st.subheader("💡 Engineering Recommendations")

        for item in recommendations:
            st.write(f"✔ {item}")

        # ==========================================================
        # Factor of Safety Gauge
        # ==========================================================

        st.divider()

        st.subheader("🎯 Factor of Safety Gauge")

        gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=fos,
                title={"text": "Factor of Safety"},
                gauge={
                    "axis": {"range": [0, 3]},
                    "bar": {"color": "darkblue"},
                    "steps": [
                        {"range": [0, 1], "color": "#ff4d4d"},
                        {"range": [1, 1.25], "color": "#ff944d"},
                        {"range": [1.25, 1.5], "color": "#ffd633"},
                        {"range": [1.5, 3], "color": "#66cc66"},
                    ],
                    "threshold": {
                        "line": {
                            "color": "black",
                            "width": 4
                        },
                        "thickness": 0.75,
                        "value": fos
                    }
                }
            )
        )

        gauge.update_layout(height=400)

        st.plotly_chart(
            gauge,
            use_container_width=True
        )
                # ==========================================================
        # Generate PDF Report
        # ==========================================================

        generate_report(
            "Slope_Report.pdf",
            height,
            slope_angle,
            cohesion,
            friction_angle,
            unit_weight,
            water_table,
            rainfall,
            seismic,
            fos,
            stability,
            confidence,
            risk_level,
            recommendations
        )

        with open("Slope_Report.pdf", "rb") as pdf_file:

            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_file,
                file_name="Slope_Stability_Report.pdf",
                mime="application/pdf"
            )

    except Exception as e:

        st.error("Prediction Failed!")

        st.exception(e)
# ==========================================================
# Prediction Summary
# ==========================================================

st.divider()

st.header("📋 Prediction Summary")

st.write(
    """
The application predicts the **Factor of Safety (FoS)** using a
Random Forest Regression model and determines the stability of the
slope using a Random Forest Classification model.
"""
)

summary_df = pd.DataFrame({

    "Parameter":[
        "Regression Model",
        "Classification Model",
        "Target 1",
        "Target 2"
    ],

    "Value":[
        "Random Forest Regressor",
        "Random Forest Classifier",
        "Factor of Safety",
        "Stable / Unstable"
    ]

})

st.table(summary_df)

# ==========================================================
# Feature Importance
# ==========================================================

st.divider()

st.header("📈 Feature Importance Analysis")

try:

    feature_df = pd.read_csv("models/feature_importance.csv")

    fig = px.bar(
        feature_df,
        x="Importance",
        y="Feature",
        orientation="h",
        text="Importance",
        title="Feature Importance"
    )

    fig.update_layout(
        height=450,
        yaxis=dict(categoryorder="total ascending")
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    with st.expander("View Feature Importance Table"):

        st.dataframe(
            feature_df,
            use_container_width=True,
            hide_index=True
        )

except FileNotFoundError:

    st.warning(
        "feature_importance.csv not found."
    )
# ==========================================================
# Prediction History
# ==========================================================

st.divider()

st.header("📜 Prediction History")

if len(st.session_state.history) > 0:

    history_df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

    csv = history_df.to_csv(index=False)

    st.download_button(
        label="⬇ Download Prediction History",
        data=csv,
        file_name="prediction_history.csv",
        mime="text/csv"
    )

else:

    st.info("No predictions yet.")
# ==========================================================
# Dataset Information
# ==========================================================

st.divider()

st.header("📂 Dataset Information")

try:

    dataset = pd.read_csv(
        "dataset/slope_dataset.csv"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Samples",
        dataset.shape[0]
    )

    c2.metric(
    "Features",
    8
    )

    c3.metric(
        "Targets",
        2
    )

except:

    st.warning(
        "Dataset not found."
    )

# ==========================================================
# About Models
# ==========================================================

st.divider()

st.header("🤖 Machine Learning Models")

left, right = st.columns(2)

with left:

    st.success("""
### Regression

Random Forest Regressor

Predicts the
Factor of Safety (FoS).
""")

with right:

    st.success("""
### Classification

Random Forest Classifier

Predicts whether the slope is

• Stable

• Unstable
""")


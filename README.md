# 🏔️ AI-Based Slope Stability Analysis Platform
> A machine learning-powered web application for geotechnical slope stability assessment using Random Forest models and an interactive Streamlit dashboard.

An AI-powered web application developed using **Python**, **Machine Learning**, and **Streamlit** to predict the **Factor of Safety (FoS)** and determine the stability of slopes based on geotechnical parameters.
https://ai-based-slope-stability-analysis-f3tn96md5y93sdk8etee2l.streamlit.app/

The application assists engineers by providing stability predictions, confidence scores, engineering recommendations, interactive visualizations, and downloadable PDF reports.

---

## 📌 Project Overview

Slope stability analysis is one of the most important tasks in geotechnical engineering. Traditionally, stability is evaluated using analytical and numerical methods.

This project demonstrates how **Machine Learning** can be used to estimate the **Factor of Safety (FoS)** and classify slopes as **Stable** or **Unstable** using geotechnical input parameters.

The application features a user-friendly dashboard built with Streamlit, making predictions easy to visualize and interpret.

---

# 🚀 Features

- Predicts **Factor of Safety (FoS)** using Random Forest Regression.
- Predicts **Stable / Unstable** condition using Random Forest Classification.
- Displays model confidence score.
- Provides engineering recommendations based on predicted FoS.
- Interactive Factor of Safety Gauge.
- Feature Importance visualization.
- Prediction History.
- Download Prediction History as CSV.
- Download professional PDF Report.
- Interactive Streamlit Dashboard.

---

# 🛠️ Technologies Used

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Web Framework | Streamlit |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas |
| Numerical Computing | NumPy |
| Model Saving | Joblib |
| Visualization | Plotly |
| PDF Report | ReportLab |

---

# 📂 Project Structure

```text
AI-Based-Slope-Stability-Analysis/
│
├── app.py
├── prediction.py
├── recommendation.py
├── report_generator.py
├── visualization.py
├── train_model.py
├── dataset_generator.py
├── README.md
├── requirements.txt
│
├── dataset/
│   └── slope_dataset.csv
│
├── models/
│   ├── best_classifier_model.pkl
│   ├── best_regression_model.pkl
│   ├── rainfall_encoder.pkl
│   ├── stability_encoder.pkl
│   └── feature_importance.csv
```

---

# 📥 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/AI-Based-Slope-Stability-Analysis.git
```

Move into the project folder

```bash
cd AI-Based-Slope-Stability-Analysis
```

Install the required packages

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# 📊 Input Parameters

The model uses the following engineering parameters:

- Height of Slope (m)
- Slope Angle (°)
- Cohesion (kPa)
- Friction Angle (°)
- Unit Weight (kN/m³)
- Water Table Depth (m)
- Rainfall Condition
- Seismic Condition

---

# 📈 Outputs

The application predicts:

- Factor of Safety (FoS)
- Stable / Unstable Classification
- Model Confidence
- Risk Level
- Engineering Recommendations
- Feature Importance
- Prediction History
- PDF Report

---

# 🧠 Machine Learning Workflow

1. Generate synthetic geotechnical dataset.
2. Preprocess categorical variables.
3. Train Random Forest Regression model.
4. Train Random Forest Classification model.
5. Save trained models using Joblib.
6. Deploy using Streamlit.
7. Generate predictions and reports.

---

# ✨ Project Highlights

- Interactive Streamlit dashboard
- Machine Learning-based prediction system
- Random Forest Regression for Factor of Safety estimation
- Random Forest Classification for Stability Prediction
- Confidence score for model predictions
- Engineering recommendations based on predicted FoS
- Interactive Plotly gauge for visualization
- Feature importance analysis
- Prediction history with CSV export
- Professional PDF report generation

## Prediction Results

> *(Insert screenshot here)*

---

## FoS Gauge

> *(Insert screenshot here)*

---

## Feature Importance

> *(Insert screenshot here)*

---

## PDF Report

> *(Insert screenshot here)*

---

# 📌 Future Improvements

- Integration with real-world geotechnical datasets.
- SHAP Explainable AI.
- GIS integration for spatial analysis.
- Multi-language support.
- Cloud deployment.
- Support for additional machine learning models.
- Export to Excel.

---

# 👩‍💻 Author

**Payaswini Sahu**

B.Tech Civil Engineering  
National Institute of Technology Rourkela

Interested in:

- Geotechnical Engineering
- Artificial Intelligence
- Machine Learning
- Data Analytics
- Civil Engineering Applications

---

# 📜 License

This project is developed for educational and research purposes.
# 📌 Future Improvements

- Train models using real-world geotechnical investigation datasets.
- Compare multiple machine learning algorithms (XGBoost, LightGBM, SVM).
- Integrate GIS-based slope mapping for spatial visualization.
- Deploy the application on Streamlit Community Cloud.
- Add user authentication and project saving functionality.
- Support batch prediction using Excel/CSV files.

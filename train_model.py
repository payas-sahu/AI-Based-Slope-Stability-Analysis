# ==========================================================
# AI-Based Slope Stability Analysis Platform
# Model Training Script
# Author: Payaswini Sahu
# ==========================================================

# ==========================
# Import Libraries
# ==========================

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import (
    RandomForestRegressor,
    RandomForestClassifier
)

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# ==========================================================
# Load Dataset
# ==========================================================

print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = pd.read_csv("dataset/slope_dataset.csv")

print("Dataset Loaded Successfully!")
print("Total Samples :", len(df))
print()

# ==========================================================
# Encode Categorical Variables
# ==========================================================

rainfall_encoder = LabelEncoder()
df["Rainfall"] = rainfall_encoder.fit_transform(df["Rainfall"])

stability_encoder = LabelEncoder()
df["Stability"] = stability_encoder.fit_transform(df["Stability"])

# Save encoders
joblib.dump(rainfall_encoder, "models/rainfall_encoder.pkl")
joblib.dump(stability_encoder, "models/stability_encoder.pkl")

print("Categorical Variables Encoded Successfully!\n")

# ==========================================================
# Feature Selection
# ==========================================================

X = df[
    [
        "Height",
        "Slope_Angle",
        "Cohesion",
        "Friction_Angle",
        "Unit_Weight",
        "Water_Table",
        "Rainfall",
        "Seismic",
    ]
]

# ==========================================================
# REGRESSION MODEL
# Predict Factor of Safety
# ==========================================================

print("=" * 60)
print("REGRESSION MODELS")
print("=" * 60)

y_reg = df["Factor_of_Safety"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_reg,
    test_size=0.20,
    random_state=42
)

print("Training Samples :", X_train.shape[0])
print("Testing Samples  :", X_test.shape[0])

models = {
    "Linear Regression": LinearRegression(),

    "Decision Tree": DecisionTreeRegressor(
        random_state=42
    ),

    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )
}

best_model = None
best_model_name = ""
best_r2 = -999

for name, model in models.items():

    print("\n" + "-" * 40)
    print(name)
    print("-" * 40)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)

    mse = mean_squared_error(y_test, predictions)

    rmse = mse ** 0.5

    r2 = r2_score(y_test, predictions)

    print("MAE :", round(mae, 4))
    print("RMSE:", round(rmse, 4))
    print("R²  :", round(r2, 4))

    if r2 > best_r2:
        best_r2 = r2
        best_model = model
        best_model_name = name

# Save Best Regression Model

joblib.dump(
    best_model,
    "models/best_regression_model.pkl"
)

print("\n")
print("=" * 60)
print("Best Regression Model :", best_model_name)
print("R² Score :", round(best_r2,4))
print("Saved Successfully!")
print("=" * 60)

# ==========================================================
# CLASSIFICATION MODEL
# Predict Stable / Unstable
# ==========================================================

print("\n")
print("=" * 60)
print("CLASSIFICATION MODEL")
print("=" * 60)

y_cls = df["Stability"]

X_train_cls, X_test_cls, y_train_cls, y_test_cls = train_test_split(
    X,
    y_cls,
    test_size=0.20,
    random_state=42
)

classifier = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

classifier.fit(
    X_train_cls,
    y_train_cls
)

cls_predictions = classifier.predict(
    X_test_cls
)

accuracy = accuracy_score(
    y_test_cls,
    cls_predictions
)

precision = precision_score(
    y_test_cls,
    cls_predictions
)

recall = recall_score(
    y_test_cls,
    cls_predictions
)

f1 = f1_score(
    y_test_cls,
    cls_predictions
)

cm = confusion_matrix(
    y_test_cls,
    cls_predictions
)

print("Accuracy :", round(accuracy,4))
print("Precision:", round(precision,4))
print("Recall   :", round(recall,4))
print("F1 Score :", round(f1,4))

print("\nConfusion Matrix")
print(cm)

# Save Classifier

joblib.dump(
    classifier,
    "models/best_classifier_model.pkl"
)

print("\nClassifier Saved Successfully!")

# ==========================================================
# Feature Importance
# ==========================================================

print("\n")
print("=" * 60)
print("FEATURE IMPORTANCE")
print("=" * 60)

importance = best_model.feature_importances_

feature_importance = pd.DataFrame({

    "Feature": X.columns,

    "Importance": importance

})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print(feature_importance)

feature_importance.to_csv(
    "models/feature_importance.csv",
    index=False
)

# ==========================================================
# END
# ==========================================================

print("\n")
print("=" * 60)
print("PROJECT COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nFiles Generated Successfully:")

print("✔ best_regression_model.pkl")
print("✔ best_classifier_model.pkl")
print("✔ rainfall_encoder.pkl")
print("✔ stability_encoder.pkl")
print("✔ feature_importance.csv")

print("\nReady for Streamlit Deployment!")
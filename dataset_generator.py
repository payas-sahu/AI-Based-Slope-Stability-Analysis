import pandas as pd
import numpy as np
num_samples = 10000
height = np.random.uniform(5, 30, num_samples)
slope_angle = np.random.uniform(20, 70, num_samples)
cohesion = np.random.uniform(5, 60, num_samples)
friction_angle = np.random.uniform(20, 45, num_samples)
unit_weight = np.random.uniform(16, 22, num_samples)
water_table = np.random.uniform(0, 10, num_samples)
rainfall = np.random.choice(
    ["Low", "Medium", "High"],
    num_samples
)
rainfall_factor = np.where(
    rainfall == "Low",
    0,
    np.where(
        rainfall == "Medium",
        0.15,
        0.30
    )
)
seismic = np.random.uniform(0.0, 0.30, num_samples)
fos = (
    1.5
    + (cohesion / 100)
    + (friction_angle / 80)
    - (height / 60)
    - (slope_angle / 120)
    - (unit_weight / 100)
    + (water_table / 25)
    - seismic
    - rainfall_factor
)
fos = np.clip(fos, 0.5, 3.0)
stability = np.where(
    fos >= 1.5,
    "Stable",
    "Unstable"
)
df = pd.DataFrame({
    "Height": height,
    "Slope_Angle": slope_angle,
    "Cohesion": cohesion,
    "Friction_Angle": friction_angle,
    "Unit_Weight": unit_weight,
    "Water_Table": water_table,
    "Rainfall": rainfall,
    "Seismic": seismic,
    "Factor_of_Safety": fos,
    "Stability": stability
})
df.to_csv("dataset/slope_dataset.csv", index=False)
print("Dataset generated successfully!")
print(df.head())
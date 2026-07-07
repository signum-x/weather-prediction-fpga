import pandas as pd
import numpy as np
import joblib
from tensorflow.keras.models import load_model

print("✔ Loading clean model...")
model = load_model("dense_temp_model_clean.h5", compile=False)

print("✔ Loading scaler...")
scaler = joblib.load("dense_scaler.pkl")

print("✔ Loading recent sensor data...")
df = pd.read_csv("synthetic_weather.csv")
features = ["temp","humidity","light","soil","aq","rain","wind"]

window = 10
vals = df[features].values

# Prepare last window
x = vals[-window:].flatten().reshape(1, -1)
x_scaled = scaler.transform(x)

pred = model.predict(x_scaled)
print("\n----------------------------------")
print(" Predicted next temperature:", pred[0][0])
print("----------------------------------\n")

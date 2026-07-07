import numpy as np
import pandas as pd
from tensorflow.keras.models import load_model
import joblib

# Load everything
df = pd.read_csv("weather.csv")
df["DateTime"] = pd.to_datetime(df["Date"] + " " + df["UT time"], format="%d-%m-%Y %H:%M")
df = df.sort_values("DateTime")
df = df.set_index("DateTime")

df = df.rename(columns={
    "Temperature (K)": "Temp",
    "Pressure (hPa)": "Pressure",
    "Wind speed (m/s)": "WindSpeed",
    "Wind direction": "WindDir",
    "Rainfall (kg/m2)": "Rain",
    "Short-wave irradiation (Wh/m2)": "Irradiation"
})

# Simulate humidity
idx = np.arange(len(df))
df["Humidity"] = 60 + 20*np.sin(2*np.pi*(idx/1440)) \
                 - (df["Temp"] - 290)*0.1 \
                 + df["Rain"]*0.5 \
                 + np.random.randn(len(df))*3

# Features
features = ["Temp","Pressure","WindSpeed","WindDir","Rain","Irradiation","Humidity"]

# Test segment
test_df = df["2019-07-01":"2019-07-31"]

scaler = joblib.load("scaler.pkl")
test_scaled = scaler.transform(test_df[features])

WINDOW = 48
model = load_model("weather_model.h5")

# Pick 15 random times
sample_indices = np.random.randint(WINDOW, len(test_scaled), 15)

results = []

for idx in sample_indices:
    X = test_scaled[idx-WINDOW:idx].reshape(1, WINDOW, len(features))
    pred = model.predict(X)[0]
    
    actual = test_df.iloc[idx][["Temp","WindSpeed","Rain"]].values
    
    results.append((test_df.index[idx], pred, actual))

# Print results
for timestamp, pred, actual in results:
    print("\nTIME:", timestamp)
    print("Predicted  => Temp(K): %.2f   Wind(m/s): %.2f   Rain(kg/m2): %.2f" % tuple(pred))
    print("Actual     => Temp(K): %.2f   Wind(m/s): %.2f   Rain(kg/m2): %.2f" % tuple(actual))

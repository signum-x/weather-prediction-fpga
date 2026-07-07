import hls4ml
from tensorflow.keras.models import load_model
import joblib
import numpy as np
import pandas as pd

print("✔ Loading Keras model...")
model = load_model('dense_temp_model.h5', compile=False)  # avoid metric deserialize error

print("✔ Loading scaler...")
scaler = joblib.load('dense_scaler.pkl')

print("✔ Reading test sensor data...")
df = pd.read_csv("synthetic_weather.csv")

# Pick last 10 samples for testing
window = 10
features = ["temp","humidity","light","soil","aq","rain","wind"]
vals = df[features].values

sample = vals[-window:].flatten().reshape(1, -1)
sample_scaled = scaler.transform(sample)

print("✔ Converting model to HLS representation...")
config = hls4ml.utils.config_from_keras_model(model, granularity='model')

hls_model = hls4ml.converters.convert_from_keras_model(
    model,
    hls_config=config,
    output_dir='hls_sim_prj',
    part='xc7z020clg400-1'  # Zynq-7000 (just a placeholder)
)

print("✔ Running HLS (C-simulation)...")
hls_model.compile()

# Run inference
keras_output = model.predict(sample_scaled)
hls_output = hls_model.predict(sample_scaled)

print("\n===== RESULTS =====")
print("Keras  model prediction:", keras_output.flatten())
print("HLS    model prediction:", hls_output.flatten())
print("===================\n")

print("✔ Simulation complete.")

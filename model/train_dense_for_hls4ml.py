import pandas as pd
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import Adam
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import joblib
import matplotlib.pyplot as plt

# Load the CSV created earlier
df = pd.read_csv("synthetic_weather.csv", parse_dates=["timestamp"])

# Features used as input
features = ["temp","humidity","light","soil","aq","rain","wind"]

# Window length (how many past minutes used to predict next minute)
window = 10

# Build training samples
X, y = [], []
vals = df[features].values
for i in range(window, len(vals)-1):
    X.append(vals[i-window:i].flatten())   # flatten window
    y.append(vals[i+1,0])                  # next temperature
X = np.array(X)
y = np.array(y)

# Normalize inputs
scaler = StandardScaler().fit(X)
Xscaled = scaler.transform(X)

# Train-test split
Xtr, Xte, ytr, yte = train_test_split(Xscaled, y, test_size=0.2, random_state=42)

# Simple Dense neural network
model = Sequential([
    Dense(64, activation="relu", input_shape=(Xtr.shape[1],)),
    Dense(32, activation="relu"),
    Dense(1)
])

model.compile(optimizer=Adam(0.001), loss="mse")

# Train model
history = model.fit(Xtr, ytr, epochs=30, batch_size=64, validation_data=(Xte, yte))

# Save model + scaler
model.save("dense_temp_model.h5")
joblib.dump(scaler, "dense_scaler.pkl")

print("Saved dense_temp_model.h5 and dense_scaler.pkl")

# Plot training loss
plt.plot(history.history['loss'], label='train')
plt.plot(history.history['val_loss'], label='val')
plt.legend()
plt.xlabel('Epoch')
plt.ylabel('MSE Loss')
plt.savefig('training_loss.png')

print("Saved training_loss.png")

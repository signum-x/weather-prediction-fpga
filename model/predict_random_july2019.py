# predict_random_july2019.py
import pandas as pd, numpy as np, joblib
from datetime import timedelta
import random

MODEL_FILE = "weather_model.pkl"
SCALER_FILE = "weather_scaler.pkl"
MASTER = "weather_cleaned.csv"
JULY = "weather_july2019.csv"
OUT = "predictions_july2019.csv"

print("Loading model and scaler...")
model = joblib.load(MODEL_FILE)
scaler = joblib.load(SCALER_FILE)

print("Loading cleaned master data and july subset...")
df = pd.read_csv("weather_cleaned.csv")   # <-- FIRST define df

df.columns = df.columns.str.strip()       # <-- THEN clean columns
print("COLUMNS:", df.columns.tolist())

if 'timestamp' in df.columns:
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.set_index('timestamp')
else:
    df.iloc[:,0] = pd.to_datetime(df.iloc[:,0])
    df = df.set_index(df.columns[0])

df = df.sort_index()
# Extract July 2019 data
july = df.loc['2019-07']
# pick 15 random timestamps in july that have sufficient preceding history (>= 4 lags)
candidates = list(july.index)
random.shuffle(candidates)
selected = []
for ts in candidates:
    # need t-1..t-4 available
    ok = True
    for lag in range(1,5):
        if ts - pd.Timedelta(minutes=15*lag) not in df.index:
            ok = False
            break
    if ok:
        selected.append(ts)
    if len(selected) >= 15:
        break

print("Selected timestamps:", selected)

rows = []
for ts in selected:
    # build features: lags 1..4 of sensor_features (same as training)
    sensor_features = ['temp_k','humidity','pressure_hpa','rainfall','swr','wind_speed','wind_dir']
    feat_vals = []
    for lag in [1,2,3,4]:
        t_prev = ts - pd.Timedelta(minutes=15*lag)
        vals = df.loc[t_prev, sensor_features].values
        feat_vals.extend(vals.tolist())
    # current sensors (as in training script)
    now_vals = df.loc[ts, ['humidity','pressure_hpa','swr']].values.tolist()
    feat_vals.extend(now_vals)
    x = np.array(feat_vals).reshape(1,-1)
    x_s = scaler.transform(x)
    pred = model.predict(x_s)[0]
    # read actual values at ts
    actual = df.loc[ts, ['temp_k','rainfall','wind_speed']].values
    rows.append({
        'timestamp': ts,
        'pred_temp_k': pred[0],
        'actual_temp_k': actual[0],
        'pred_rainfall': pred[1],
        'actual_rainfall': actual[1],
        'pred_wind_speed': pred[2],
        'actual_wind_speed': actual[2]
    })

out_df = pd.DataFrame(rows)
out_df.to_csv(OUT, index=False)
print("Wrote predictions to", OUT)
print(out_df)

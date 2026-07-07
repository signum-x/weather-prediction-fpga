# Machine Learning Model

This folder contains the complete Machine Learning pipeline used to develop the FPGA-based weather prediction system. The model was trained using historical weather data in Python before being converted into hardware-compatible logic for FPGA implementation.

The workflow includes data preprocessing, model training, model optimization, HLS conversion, simulation, and prediction.

---

# Folder Contents

| File | Description |
|------|-------------|
| `train_weather_model.py` | Trains the weather prediction model using the processed weather dataset. |
| `weather_model.pkl` | Saved trained machine learning model. |
| `weather_scaler.pkl` | Feature scaler used during model training and inference. |
| `dense_scaler.pkl` | Scaler used for the dense neural network/HLS conversion pipeline. |
| `train_dense_for_hls4ml.py` | Trains the dense neural network model for HLS conversion. |
| `convert_to_hls.py` | Converts the trained neural network into an HLS-compatible implementation using hls4ml. |
| `simulate_hls.py` | Simulates the generated HLS model and verifies prediction accuracy. |
| `clean_save_model.py` | Cleans and saves the trained model into deployment-ready format. |
| `fix_model.py` | Utility script used to repair or modify the trained model before deployment. |
| `predict_local.py` | Performs predictions using manually entered weather parameters. |
| `predict_random.py` | Tests the trained model using randomly selected samples from the dataset. |
| `predict_random_july2019.py` | Evaluates model performance using unseen July 2019 weather data. |
| `training_loss.png` | Training loss curve generated during model training. |

---

# Machine Learning Workflow

```
Raw Weather Dataset
        │
        ▼
prepare_weather_data.py
        │
        ▼
Feature Scaling
(weather_scaler.pkl)
        │
        ▼
train_weather_model.py
        │
        ▼
weather_model.pkl
        │
        ▼
clean_save_model.py
        │
        ▼
convert_to_hls.py
        │
        ▼
Hardware Compatible Model
        │
        ▼
simulate_hls.py
        │
        ▼
Verilog / FPGA Implementation
```

---

# Model Features

Input Features

- Temperature
- Relative Humidity
- Atmospheric Pressure
- Wind Speed

Model Outputs

- Predicted Temperature
- Predicted Rainfall
- Predicted Wind Speed

---

# Training Pipeline

1. Load and preprocess historical weather data.
2. Scale input features.
3. Train the machine learning model.
4. Save the trained model.
5. Convert the model for FPGA deployment.
6. Validate the converted model using HLS simulation.
7. Integrate the generated hardware model into the FPGA design.

---

# Running the Model

## Train the Model

```bash
python train_weather_model.py
```

---

## Convert to HLS

```bash
python convert_to_hls.py
```

---

## Simulate HLS Model

```bash
python simulate_hls.py
```

---

## Test Predictions

```bash
python predict_local.py
```

or

```bash
python predict_random.py
```

---

# Technologies Used

- Python 3
- NumPy
- Pandas
- Scikit-learn
- TensorFlow / Keras
- hls4ml
- Joblib
- Matplotlib

---

# Integration with FPGA

The trained machine learning model is converted into an FPGA-compatible implementation using hls4ml. The generated hardware design is integrated with the Verilog-based weather prediction system implemented in Vivado, enabling real-time inference using live environmental sensor data.

---

# Notes

This folder contains only the machine learning development pipeline. The FPGA implementation, Verilog source code, and simulation testbench are located in the `fpga/` directory, while live sensor acquisition and ESP32 communication scripts are located in the `python/` directory.

---

## Author

**Ratna Paul**

Department of Electronics and Communication Engineering

National Institute of Technology Goa

**B.Tech Major Project – FPGA-Based Real-Time Weather Forecasting Using Machine Learning**
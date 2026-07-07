# FPGA-Based Real-Time Weather Forecasting Using Machine Learning

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Verilog](https://img.shields.io/badge/Verilog-HDL-orange)
![Vivado](https://img.shields.io/badge/AMD%20Vivado-FPGA-red)
![ESP32](https://img.shields.io/badge/ESP32-IoT-green)
![Arduino](https://img.shields.io/badge/Arduino-UNO-00979D)
![License](https://img.shields.io/badge/License-MIT-yellow)

</p>

---

## Overview

This project presents a **real-time FPGA-based weather forecasting system** that combines Machine Learning, embedded sensors, FPGA hardware acceleration, and IoT technologies.

Environmental data collected from physical sensors is processed through a Python sensor fusion module and supplied to a hardware inference engine implemented in **Verilog HDL**. The generated weather predictions are transmitted to an **ESP32**, which hosts a web dashboard for real-time monitoring.

The project demonstrates the complete workflow from sensor acquisition to hardware inference and wireless visualization.

---

# System Architecture

<p align="center">

<img src="images/hardware_architecture.png" width="900">

</p>

---

# Features

- Real-time environmental sensing
- FPGA-based machine learning inference
- Verilog HDL implementation
- Vivado behavioral simulation
- Arduino sensor interface
- Smartphone barometer integration
- Python sensor fusion
- ESP32 wireless web dashboard
- Live prediction visualization
- Modular hardware/software architecture

---

# Hardware Components

| Component | Purpose |
|-----------|----------|
| Arduino UNO | Sensor acquisition |
| ESP32 | Wi-Fi communication & web server |
| DHT22 | Temperature & Humidity |
| LDR Module | Ambient Light Measurement |
| Cup Anemometer | Wind Speed |
| Smartphone Barometer | Atmospheric Pressure |
| PC | Vivado FPGA Simulation |

---

# Software Stack

- Python 3
- Verilog HDL
- AMD Xilinx Vivado
- Arduino IDE
- ESP32 Arduino Framework
- TensorFlow / Keras
- NumPy
- Pandas
- Scikit-learn
- hls4ml
- PySerial
- Requests

---

# Repository Structure

```text
fpga-weather-forecast-ml/

├── docs/
├── images/
├── hardware/
├── fpga/
├── python/
├── esp32/
├── model/
├── dataset/
├── results/
├── references/
│
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

---

# Project Workflow

```
Live Sensors
      │
      ▼
Arduino UNO
      │
      ▼
Python Sensor Fusion
      │
      ▼
sensor_values.txt
      │
      ▼
FPGA Inference Engine
(Verilog HDL)
      │
      ▼
fpga_predictions.txt
      │
      ▼
Python Post Processing
      │
      ▼
ESP32
      │
      ▼
Wi-Fi Web Dashboard
```

---

# Sensor Inputs

The system continuously acquires:

- Temperature
- Relative Humidity
- Atmospheric Pressure
- Ambient Light
- Wind Speed

---

# FPGA Processing

The FPGA hardware performs machine learning inference using a hardware implementation developed in Verilog HDL.

The inference engine processes environmental parameters and generates weather prediction outputs with low-latency hardware execution.

---

# ESP32 Dashboard

The ESP32 hosts a lightweight web server that displays the FPGA prediction results over Wi-Fi.

Displayed values include:

- Predicted Temperature
- Rainfall Prediction
- Wind Level

---

# Project Images

## Hardware Architecture

<p align="center">

<img src="images/hardware_architecture.png" width="900">

</p>

---

## System Flow

<p align="center">

<img src="images/system_flow.png" width="900">

</p>

---

## Decision Tree

<p align="center">

<img src="images/decision_tree.png" width="800">

</p>

---

## FPGA Waveform

<p align="center">

<img src="images/fpga_waveform.png" width="900">

</p>

---

## ESP32 Dashboard

<p align="center">

<img src="images/web_dashboard.png" width="700">

</p>

---

# Installation

Clone the repository

```bash
git clone https://github.com/<your-username>/fpga-weather-forecast-ml.git

cd fpga-weather-forecast-ml
```

Install Python dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Project

### Step 1

Upload the ESP32 firmware.

```
esp32/weather_dashboard.ino
```

---

### Step 2

Upload the Arduino sensor code.

---

### Step 3

Run sensor fusion.

```bash
python python/fusion.py
```

---

### Step 4

Run the FPGA simulation in Vivado.

---

### Step 5

Run

```bash
python python/send_predictions.py
```

---

### Step 6

Open the ESP32 IP address in a web browser.

---

# Folder Description

| Folder | Purpose |
|----------|---------|
| docs | Report & Presentation |
| images | Figures & Diagrams |
| hardware | Wiring & Hardware Documentation |
| fpga | Verilog Design & Simulation |
| python | Sensor Fusion & Automation |
| esp32 | Web Dashboard |
| model | Machine Learning Pipeline |
| dataset | Weather Dataset |
| results | Simulation & Prediction Results |
| references | Datasheets & Bibliography |

---

# Future Improvements

- Physical FPGA board deployment
- Direct FPGA–ESP32 communication
- Real-time cloud data logging
- Mobile application
- Weather map visualization
- Additional environmental sensors
- Improved ML models
- Hardware optimization for reduced resource utilization

---

# Author

**Ratna Paul**

Department of Electronics and Communication Engineering

National Institute of Technology Goa

B.Tech Major Project

---

# License

This project is released under the MIT License.

See the `LICENSE` file for details.

---

# Acknowledgements

- National Institute of Technology Goa
- AMD Xilinx
- Arduino
- Espressif Systems
- TensorFlow
- Scikit-learn
- Python Software Foundation
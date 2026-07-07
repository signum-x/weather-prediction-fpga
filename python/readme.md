# Python Module

This folder contains the Python scripts responsible for real-time sensor acquisition, sensor fusion, FPGA communication, and ESP32 integration. The Python layer acts as the bridge between the physical sensors and the FPGA inference engine, as well as between the FPGA predictions and the IoT web dashboard.

---

# Folder Contents

| File | Description |
|------|-------------|
| `fusion.py` | Reads live sensor values from the Arduino and smartphone barometer, performs sensor fusion, and generates `sensor_values.txt`. |
| `get_pressure.py` | Retrieves atmospheric pressure from the smartphone barometer application via HTTP API. |
| `send_predictions.py` | Reads FPGA prediction outputs, converts them into user-friendly values, and sends them to the ESP32 via serial communication. |
| `requirements.txt` | Python package dependencies required to run the project. |

---

# Python Workflow

The Python layer performs four major tasks:

1. Acquire sensor data.
2. Fuse environmental parameters into a common format.
3. Exchange data with the FPGA simulation.
4. Transmit weather predictions to the ESP32 dashboard.

```
Arduino Sensors
      │
      ├── DHT22
      ├── LDR
      └── Wind Sensor
      │
      ▼
fusion.py
      ▲
      │
get_pressure.py
(Smartphone Barometer)
      │
      ▼
sensor_values.txt
      │
      ▼
Vivado FPGA Simulation
      │
      ▼
fpga_predictions.txt
      │
      ▼
send_predictions.py
      │
      ▼
ESP32 Web Server
      │
      ▼
Web Dashboard
```

---

# Script Descriptions

## fusion.py

Responsibilities:

- Reads Temperature and Humidity from Arduino.
- Reads Light Intensity from Arduino.
- Reads Wind Speed from Arduino.
- Reads Atmospheric Pressure from the smartphone.
- Combines all sensor values.
- Writes the fused data into `sensor_values.txt`.

Output format:

```text
306
77
1004
11
```

Where:

| Line | Parameter |
|------|-----------|
| 1 | Temperature (Kelvin) |
| 2 | Relative Humidity (%) |
| 3 | Pressure (hPa) |
| 4 | Wind Speed (scaled integer) |

---

## get_pressure.py

Responsibilities:

- Connects to the smartphone pressure sensor application.
- Reads atmospheric pressure using the phone's built-in barometer.
- Supplies the pressure value to `fusion.py`.

---

## send_predictions.py

Responsibilities:

- Reads `fpga_predictions.txt`.
- Converts predicted temperature from Kelvin to Celsius.
- Converts rainfall index into descriptive categories.
- Sends formatted prediction data to the ESP32 through serial communication.

Example output:

```text
31,Light Rain,7
```

Meaning:

- Temperature: 31 °C
- Rainfall: Light Rain
- Wind Level: 7

---

# Execution Order

Run the scripts in the following order:

### Step 1

Start sensor acquisition.

```bash
python fusion.py
```

---

### Step 2

Run the FPGA simulation in Vivado.

This generates:

```
fpga_predictions.txt
```

---

### Step 3

Transmit FPGA predictions to the ESP32.

```bash
python send_predictions.py
```

---

# Dependencies

Install all required Python packages using:

```bash
pip install -r requirements.txt
```

---

# Design Features

- Real-time sensor acquisition
- Multi-sensor data fusion
- Smartphone barometer integration
- Automatic FPGA input generation
- FPGA prediction post-processing
- ESP32 serial communication
- Modular Python implementation

---

# Development Tools

- Python 3.x
- NumPy
- Pandas
- Requests
- PySerial
- Scikit-learn
- Matplotlib

---

# Notes

The Python layer serves as the communication bridge between the embedded sensing hardware, FPGA simulation environment, and IoT dashboard. It enables real-time environmental monitoring while remaining modular enough to support deployment on future FPGA hardware with minimal modifications.

---

## Author

**Ratna Paul**

Department of Electronics and Communication Engineering

National Institute of Technology Goa

B.Tech Major Project – FPGA-Based Real-Time Weather Forecasting Using Machine Learning
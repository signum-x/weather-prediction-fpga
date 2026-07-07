import serial
import time

# ==========================================
# ESP32 SERIAL PORT
# ==========================================

esp = serial.Serial('COM5', 115200)

# ==========================================
# FPGA PREDICTION FILE
# ==========================================

prediction_file = r"C:\temp_viv\live_weather\live_weather.sim\fpga_predictions.txt"

# ==========================================
# RAIN CATEGORY FUNCTION
# ==========================================

def rain_category(value):

    if value == 0:
        return "No Rain"

    elif value <= 10:
        return "Light Rain"

    elif value <= 30:
        return "Moderate Rain"

    elif value <= 80:
        return "Heavy Rain"

    else:
        return "Storm"


# ==========================================
# MAIN LOOP
# ==========================================

while True:

    try:

        # ==================================
        # READ FPGA PREDICTIONS
        # ==================================

        with open(prediction_file, "r") as f:

            lines = f.readlines()

        # ==================================
        # EXTRACT VALUES
        # ==================================

        pred_temp_k = int(lines[0].strip())

        pred_rain = int(lines[1].strip())

        pred_wind = int(lines[2].strip())

        # ==================================
        # CONVERT TEMP TO CELSIUS
        # ==================================

        pred_temp_c = pred_temp_k - 273

        # ==================================
        # CONVERT RAIN TO WORDS
        # ==================================

        rain_text = rain_category(pred_rain)

        # ==================================
        # CREATE MESSAGE
        # ==================================

        message = f"{pred_temp_c},{rain_text},{pred_wind}\n"

        # ==================================
        # SEND TO ESP32
        # ==================================

        esp.write(message.encode())

        # ==================================
        # DISPLAY
        # ==================================

        print("\n===== FPGA PREDICTIONS =====")

        print("Predicted Temp :", pred_temp_c, "C")

        print("Rain Prediction:", rain_text)

        print("Predicted Wind :", pred_wind)

        print("\nSent To ESP32!")

    except Exception as e:

        print("Error:", e)

    time.sleep(2)
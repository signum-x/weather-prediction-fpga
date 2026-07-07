```python id="d1r7mb"
import serial
import wave

PORT = 'COM5'   # CHANGE THIS
BAUD = 115200

sample_rate = 8000
seconds = 5

num_bytes = sample_rate * seconds

ser = serial.Serial(PORT, BAUD)

print("Recording...")

audio = ser.read(num_bytes)

print("Saving WAV...")

wav = wave.open("output.wav", "wb")
wav.setnchannels(1)
wav.setsampwidth(1)
wav.setframerate(sample_rate)
wav.writeframes(audio)
wav.close()

print("Done.")
```

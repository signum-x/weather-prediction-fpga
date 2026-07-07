# convert_to_hls.py
import hls4ml
from tensorflow.keras.models import load_model

# FIX: load the model WITHOUT compiling to avoid Keras mse deserialize error
model = load_model('dense_temp_model.h5', compile=False)

# Create an hls4ml config from the model
config = hls4ml.utils.config_from_keras_model(model, granularity='model')

# Example precision setting (optional)
# config['Model']['Precision'] = 'ap_fixed<16,6>'

# Convert to an HLS project
hls_model = hls4ml.converters.convert_from_keras_model(
    model,
    hls_config=config,
    output_dir='hls4ml_prj',
    part='xcku115-flvb2104-2-i'  # You can leave this; it's only for Vivado
)

print("✔ HLS conversion done.")
print("⚠ Vivado HLS will NOT run on Windows unless installed separately.")
print("✔ Verilog files still generated in: hls4ml_prj/firmware/")

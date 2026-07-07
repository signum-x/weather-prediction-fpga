from tensorflow.keras.models import load_model, save_model

# Load normally BUT without compiling the training config
model = load_model("dense_temp_model.h5", compile=False)

# Save in clean format that TF can load anywhere
model.save("dense_temp_model_clean.h5", include_optimizer=False)

print("✔ Model cleaned and saved as dense_temp_model_clean.h5")

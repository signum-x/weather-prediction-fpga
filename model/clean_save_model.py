from tensorflow.keras.models import load_model
model = load_model("dense_temp_model.h5", compile=False)
model.save("dense_temp_model_clean.h5", include_optimizer=False)
print("Saved cleaned model as dense_temp_model_clean.h5")

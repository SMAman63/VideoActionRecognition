import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from data_loader import extract_frames, SEQUENCE_LENGTH, IMAGE_HEIGHT, IMAGE_WIDTH, SELECTED_CLASSES

MODEL_PATH = r"d:\Sem 7 project\Computer Vision _IP\backend\model\activity_model.h5"

# Load model once
try:
    model = load_model(MODEL_PATH)
    print("Model loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

def predict_video(video_path):
    if model is None:
        return {"error": "Model not loaded. Please train the model first."}
        
    # Extract frames
    frames = extract_frames(video_path, num_frames=SEQUENCE_LENGTH)
    
    if frames is None or frames.shape != (SEQUENCE_LENGTH, IMAGE_HEIGHT, IMAGE_WIDTH, 3):
        return {"error": "Could not extract sufficient frames from video."}
        
    # Expand dims to match model input (1, 20, 64, 64, 3)
    input_data = np.expand_dims(frames, axis=0)
    
    # Predict
    predictions = model.predict(input_data)
    class_index = np.argmax(predictions[0])
    confidence = float(predictions[0][class_index])
    class_name = SELECTED_CLASSES[class_index]
    
    return {
        "class": class_name,
        "confidence": confidence,
        "predictions": {cls: float(conf) for cls, conf in zip(SELECTED_CLASSES, predictions[0])}
    }

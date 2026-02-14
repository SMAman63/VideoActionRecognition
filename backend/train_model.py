import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import TimeDistributed, Conv2D, MaxPooling2D, Flatten, LSTM, Dense, Dropout
from tensorflow.keras.optimizers import Adam
from sklearn.model_selection import train_test_split
from data_loader import load_data, SEQUENCE_LENGTH, IMAGE_HEIGHT, IMAGE_WIDTH, SELECTED_CLASSES

# Dataset Path
DATASET_PATH = r"d:\Sem 7 project\Computer Vision _IP\UCF50"
MODEL_SAVE_PATH = r"d:\Sem 7 project\Computer Vision _IP\backend\model\activity_model.h5"

def create_model(num_classes):
    model = Sequential()
    
    # CNN layers (TimeDistributed)
    model.add(TimeDistributed(Conv2D(32, (3,3), activation='relu'), input_shape=(SEQUENCE_LENGTH, IMAGE_HEIGHT, IMAGE_WIDTH, 3)))
    model.add(TimeDistributed(MaxPooling2D(2,2)))
    model.add(TimeDistributed(Conv2D(64, (3,3), activation='relu')))
    model.add(TimeDistributed(MaxPooling2D(2,2)))
    model.add(TimeDistributed(Flatten()))

    # LSTM layer
    model.add(LSTM(64))
    model.add(Dropout(0.5))

    # Output layer
    model.add(Dense(num_classes, activation='softmax'))

    return model

def main():
    # Load data
    X, y = load_data(DATASET_PATH, SELECTED_CLASSES)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"Training samples: {X_train.shape[0]}")
    print(f"Testing samples: {X_test.shape[0]}")
    
    # Build model
    model = create_model(len(SELECTED_CLASSES))
    
    model.compile(loss='categorical_crossentropy', optimizer=Adam(learning_rate=0.0005), metrics=['accuracy'])
    model.summary()
    
    # Train
    # Using fewer epochs for demonstration/quick setup as requested, but user code had 10.
    # I'll stick to 10 or maybe 5 to be safe on time. Let's do 5 for now to ensure it works, user can increase later.
    history = model.fit(X_train, y_train, epochs=5, validation_data=(X_test, y_test), batch_size=4)
    
    # Save model
    model.save(MODEL_SAVE_PATH)
    print(f"Model saved to {MODEL_SAVE_PATH}")

if __name__ == "__main__":
    main()

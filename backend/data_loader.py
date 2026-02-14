import os
import cv2
import numpy as np
from tensorflow.keras.utils import to_categorical

# Define the 18 selected action classes
SELECTED_CLASSES = [
    "Basketball",
    "Diving",
    "HorseRace",
    "JumpRope",
    "VolleyballSpiking",
    "WalkingWithDog",
    "BenchPress",
    "Biking",
    "GolfSwing",
    "HighJump",
    "Kayaking",
    "PullUps",
    "PushUps",
    "RopeClimbing",
    "SkateBoarding",
    "SoccerJuggling",
    "Swing",
    "TrampolineJumping"
]

SEQUENCE_LENGTH = 20
IMAGE_HEIGHT = 64
IMAGE_WIDTH = 64

def extract_frames(video_path, num_frames=SEQUENCE_LENGTH):
    """
    Extracts a fixed number of frames from a video, resizes and normalizes them.
    """
    frames = []
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return None
        
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    frame_interval = max(total_frames // num_frames, 1)
    
    count = 0
    saved_count = 0
    
    while saved_count < num_frames and cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        if count % frame_interval == 0:
            frame = cv2.resize(frame, (IMAGE_WIDTH, IMAGE_HEIGHT))
            frame = frame / 255.0  # Normalize pixel values
            frames.append(frame)
            saved_count += 1
        count += 1
    cap.release()

    # If video is shorter than expected, pad with the last frame
    if len(frames) > 0:
        while len(frames) < num_frames:
            frames.append(frames[-1])
    else:
        # Handle case where no frames were extracted
        return None
    
    return np.array(frames)

def load_data(dataset_path, classes=SELECTED_CLASSES):
    """
    Loads videos from the dataset directory and prepares X and y.
    """
    X = []
    y = []

    print(f"Loading data from {dataset_path}...")

    for class_index, cls in enumerate(classes):
        class_path = os.path.join(dataset_path, cls)
        if not os.path.exists(class_path):
            print(f"Warning: Class folder {cls} not found at {class_path}")
            continue
            
        videos = os.listdir(class_path)
        print(f"Processing {cls}: {len(videos)} videos")

        for video in videos:
            video_path = os.path.join(class_path, video)
            frames = extract_frames(video_path, num_frames=SEQUENCE_LENGTH)
            
            if frames is not None and frames.shape == (SEQUENCE_LENGTH, IMAGE_HEIGHT, IMAGE_WIDTH, 3):
                X.append(frames)
                y.append(class_index)

    X = np.array(X)
    y = to_categorical(y, num_classes=len(classes))

    print("Data Loaded:")
    print("X shape:", X.shape)
    print("y shape:", y.shape)
    
    return X, y

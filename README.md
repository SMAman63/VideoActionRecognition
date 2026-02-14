# Neural Action Classifier

A futuristic video action recognition system using CNN+LSTM trained on the UCF50 dataset.

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Dataset**:
    Ensure the UCF50 dataset is located at: `d:\Sem 7 project\Computer Vision _IP\UCF50`

## Training the Model

Before running the app, you must train the model.

1.  Navigate to the project directory.
2.  Run the training script:
    ```bash
    python backend/train_model.py
    ```
    This will save the model to `backend/model/activity_model.h5`.

## Running the Application

1.  Start the Flask server:
    ```bash
    python backend/app.py
    ```
2.  Open your browser and navigate to: `http://localhost:5000`

## Usage

1.  Drag and drop a video file into the "INITIALIZE DATA STREAM" zone.
2.  Click "INITIATE SCAN".
3.  The system will analyze the video and display the detected action and confidence score.

## Test Videos

Place your test videos in the `test_videos` folder (create it if it doesn't exist) to easily access them.

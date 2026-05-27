import os
import librosa
import numpy as np


# Function to extract MFCC features
def extract_features(file_path):

    # Load audio
    signal, sr = librosa.load(file_path, sr=16000)

    # Remove silence
    signal, _ = librosa.effects.trim(signal)

    # Extract MFCC
    mfcc = librosa.feature.mfcc(
        y=signal,
        sr=sr,
        n_mfcc=40
    )

    # Take mean of MFCC
    mfcc = np.mean(mfcc.T, axis=0)

    return mfcc


# Dataset path
dataset_path = "../dataset"

# Empty lists
X = []
y = []

# Loop through emotion folders
for folder in os.listdir(dataset_path):

    folder_path = os.path.join(dataset_path, folder)

    # Skip non-folder files
    if not os.path.isdir(folder_path):
        continue

    print("Processing:", folder)

    # Loop through audio files
    for file in os.listdir(folder_path):

        if file.endswith(".wav"):

            file_path = os.path.join(folder_path, file)

            try:
                features = extract_features(file_path)

                X.append(features)

                y.append(folder)

            except Exception as e:
                print("Error processing:", file)
                print(e)


# Convert to numpy arrays
X = np.array(X)
y = np.array(y)

print("\nDataset Loaded Successfully")

print("Feature Shape:", X.shape)

print("Labels Shape:", y.shape)

print("First Emotion Label:", y[0])
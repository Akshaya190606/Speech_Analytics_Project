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

    return mfcc


# Test audio file
audio_path = "../dataset/OAF_angry/OAF_back_angry.wav"

features = extract_features(audio_path)

print("MFCC Feature Shape:", features.shape)

print(features)
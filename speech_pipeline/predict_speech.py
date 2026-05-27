import librosa
import numpy as np

from tensorflow.keras.models import load_model
from sklearn.preprocessing import LabelEncoder


# Load trained model
model = load_model("../models/speech_emotion_model.h5")


# Emotion labels
emotion_labels = [
    'OAF_angry',
    'OAF_disgust',
    'OAF_Fear',
    'OAF_happy',
    'OAF_neutral',
    'OAF_Pleasant_surprise',
    'OAF_Sad',
    'YAF_angry',
    'YAF_disgust',
    'YAF_fear',
    'YAF_happy',
    'YAF_neutral',
    'YAF_pleasant_surprised',
    'YAF_sad'
]


# Feature extraction function
def extract_features(file_path):

    signal, sr = librosa.load(file_path, sr=16000)

    signal, _ = librosa.effects.trim(signal)

    mfcc = librosa.feature.mfcc(
        y=signal,
        sr=sr,
        n_mfcc=40
    )

    mfcc = np.mean(mfcc.T, axis=0)

    return mfcc


# Test audio file
audio_path = "../dataset/OAF_happy/OAF_back_happy.wav"


# Extract features
features = extract_features(audio_path)

features = np.expand_dims(features, axis=0)


# Predict
prediction = model.predict(features)

predicted_index = np.argmax(prediction)

predicted_emotion = emotion_labels[predicted_index]


print("\nPredicted Emotion:", predicted_emotion)
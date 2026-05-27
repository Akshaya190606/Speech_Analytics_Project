import os
import librosa
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.utils import to_categorical


# Function to extract MFCC features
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


# Dataset path
dataset_path = "../dataset"

X = []
y = []

# Load dataset
for folder in os.listdir(dataset_path):

    folder_path = os.path.join(dataset_path, folder)

    if not os.path.isdir(folder_path):
        continue

    print("Processing:", folder)

    for file in os.listdir(folder_path):

        if file.endswith(".wav"):

            file_path = os.path.join(folder_path, file)

            try:
                features = extract_features(file_path)

                X.append(features)

                y.append(folder)

            except Exception as e:
                print("Error:", e)


# Convert to numpy arrays
X = np.array(X)
y = np.array(y)

print("Dataset Loaded")


# Encode labels
encoder = LabelEncoder()

y = encoder.fit_transform(y)

# Convert labels to categorical
y = to_categorical(y)


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Build model
model = Sequential()

model.add(Dense(256, activation='relu', input_shape=(40,)))

model.add(Dense(128, activation='relu'))

model.add(Dense(64, activation='relu'))

model.add(Dense(y.shape[1], activation='softmax'))


# Compile model
model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)


# Train model
history = model.fit(
    X_train,
    y_train,
    epochs=30,
    batch_size=32,
    validation_data=(X_test, y_test)
)


# Evaluate model
loss, accuracy = model.evaluate(X_test, y_test)

print("\nTest Accuracy:", accuracy)


# Save model
model.save("../models/speech_emotion_model.h5")

print("Model Saved Successfully")
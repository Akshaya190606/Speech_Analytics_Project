import librosa

# Function to load audio
def preprocess_audio(file_path):

    # Load audio file
    signal, sr = librosa.load(file_path, sr=16000)

    # Remove silence
    signal, _ = librosa.effects.trim(signal)

    return signal, sr


# Test audio file
audio_path = "../dataset/OAF_angry/OAF_back_angry.wav"

signal, sr = preprocess_audio(audio_path)

print("Audio Loaded Successfully")
print("Signal Shape:", signal.shape)
print("Sample Rate:", sr)
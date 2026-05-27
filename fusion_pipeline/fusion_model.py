import random


# Speech prediction
speech_emotion = "angry"

# Text prediction
text_emotion = "neutral"


# Fusion logic
def fuse_emotions(speech, text):

    # If both same
    if speech == text:
        return speech

    # If different, prioritize speech
    else:
        return speech


# Final emotion
final_emotion = fuse_emotions(
    speech_emotion,
    text_emotion
)

print("Speech Emotion :", speech_emotion)

print("Text Emotion :", text_emotion)

print("Final Emotion :", final_emotion)
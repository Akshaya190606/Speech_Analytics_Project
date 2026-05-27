from transformers import pipeline

# Load sentiment analysis pipeline
classifier = pipeline("sentiment-analysis")

# Test sentence
sentence = "I am feeling very happy today"

# Predict sentiment
result = classifier(sentence)

print("Prediction Result:")

print(result)
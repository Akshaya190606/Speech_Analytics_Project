import re


# Function to clean text
def clean_text(text):

    # Convert to lowercase
    text = text.lower()

    # Remove special characters
    text = re.sub(r'[^a-zA-Z ]', '', text)

    return text


# Test sentence
sentence = "I am VERY Happy today!!!"

cleaned = clean_text(sentence)

print("Original Text:", sentence)

print("Cleaned Text:", cleaned)

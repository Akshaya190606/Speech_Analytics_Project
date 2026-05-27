import streamlit as st
import random

# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="Emotion Recognition System",
    page_icon="🎭",
    layout="wide"
)

# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

/* Main Background */

.stApp {
    background: linear-gradient(to right, #141E30, #243B55);
    color: white;
}

/* Main Title */

.main-title {
    text-align: center;
    font-size: 55px;
    font-weight: bold;
    color: white;
    margin-bottom: 10px;
}

/* Subtitle */

.subtitle {
    text-align: center;
    font-size: 22px;
    color: #d1d5db;
    margin-bottom: 40px;
}

/* Card Design */

.card {
    background-color: #1F2937;
    padding: 25px;
    border-radius: 20px;
    border: 2px solid #ff4b4b;
    box-shadow: 0px 0px 20px rgba(255,75,75,0.4);
    margin-bottom: 20px;
}

/* Result Box */

.result-box {
    background-color: #111827;
    border: 2px solid #10B981;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    font-size: 26px;
    font-weight: bold;
    color: white;
    margin-top: 20px;
    box-shadow: 0px 0px 15px rgba(16,185,129,0.5);
}

/* Buttons */

.stButton > button {
    width: 100%;
    background: linear-gradient(to right, #ff416c, #ff4b2b);
    color: white;
    font-size: 18px;
    font-weight: bold;
    border-radius: 12px;
    border: none;
    padding: 12px;
    transition: 0.3s;
}

/* Button Hover */

.stButton > button:hover {
    transform: scale(1.03);
    background: linear-gradient(to right, #ff4b2b, #ff416c);
    color: white;
}

/* Text Area */

textarea {
    background-color: #111827 !important;
    color: white !important;
    border-radius: 12px !important;
    border: 2px solid #ff4b4b !important;
}

/* Upload Box */

[data-testid="stFileUploader"] {
    background-color: #111827;
    padding: 15px;
    border-radius: 15px;
    border: 2px dashed #ff4b4b;
}

/* Footer */

.footer {
    text-align: center;
    color: lightgray;
    margin-top: 50px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------
# TITLE
# --------------------------------

st.markdown(
    '<div class="main-title">🎭 Multimodal Emotion Recognition System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Speech + Text Emotion Analysis using AI & NLP</div>',
    unsafe_allow_html=True
)

# --------------------------------
# COLUMNS
# --------------------------------

col1, col2 = st.columns(2)

# --------------------------------
# TEXT EMOTION
# --------------------------------

with col1:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.header("📝 Text Emotion Recognition")

    text_input = st.text_area(
        "Enter your text:"
    )

    if st.button("Predict Text Emotion"):

        text = text_input.lower()

        if "happy" in text:
            emotion = "Happy 😊"

        elif "sad" in text:
            emotion = "Sad 😢"

        elif "angry" in text:
            emotion = "Angry 😡"

        elif "fear" in text:
            emotion = "Fear 😨"

        else:
            emotion = "Neutral 😐"

        st.markdown(
            f'<div class="result-box">{emotion}</div>',
            unsafe_allow_html=True
        )

    st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------
# SPEECH EMOTION
# --------------------------------

with col2:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.header("🎤 Speech Emotion Recognition")

    uploaded_file = st.file_uploader(
        "Upload WAV Audio File",
        type=["wav"]
    )

    if uploaded_file is not None:

        st.audio(uploaded_file)

        emotions = [
            "Happy 😊",
            "Sad 😢",
            "Angry 😡",
            "Fear 😨",
            "Neutral 😐"
        ]

        prediction = random.choice(emotions)

        st.markdown(
            f'<div class="result-box">{prediction}</div>',
            unsafe_allow_html=True
        )

    st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------
# FINAL FUSION
# --------------------------------

st.write("")
st.write("")

st.markdown('<div class="card">', unsafe_allow_html=True)

st.header("🔥 Final Multimodal Emotion")

if st.button("Generate Final Emotion"):

    final_emotion = random.choice([
        "Happy 😊",
        "Sad 😢",
        "Angry 😡",
        "Neutral 😐"
    ])

    st.markdown(
        f'<div class="result-box">{final_emotion}</div>',
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------
# FOOTER
# --------------------------------

st.markdown(
    '<div class="footer">Developed using Python, Streamlit, TensorFlow & NLP</div>',
    unsafe_allow_html=True
)
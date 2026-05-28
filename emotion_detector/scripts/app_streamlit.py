# scripts/app_streamlit.py
"""
Run: streamlit run scripts/app_streamlit.py
Upload wav file -> predict & show spectrogram
"""

import streamlit as st
import soundfile as sf
import numpy as np
import matplotlib.pyplot as plt
import librosa.display
from predict import predict_audio

st.set_page_config(page_title="SpokenEdge - Emotion Detector", layout="centered")

st.title("SpokenEdge — Speech Emotion Detector")
uploaded = st.file_uploader("Upload a WAV file", type=["wav", "mp3"])

if uploaded is not None:
    # Save uploaded to temp
    with open("temp_upload.wav", "wb") as f:
        f.write(uploaded.read())

    st.audio("temp_upload.wav")
    label, conf, top = predict_audio("temp_upload.wav")
    st.subheader(f"Predicted Emotion: {label}  (Confidence: {conf:.2f})")
    st.write("Top predictions:")
    for l, p in top:
        st.write(f"- {l}: {p:.3f}")

    # Show spectrogram
    y, sr = librosa.load("temp_upload.wav", sr=22050)
    S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128)
    S_db = librosa.power_to_db(S, ref=np.max)
    fig, ax = plt.subplots(figsize=(6,3))
    librosa.display.specshow(S_db, sr=sr, x_axis='time', y_axis='mel', ax=ax)
    ax.set_title("Mel Spectrogram")
    st.pyplot(fig)

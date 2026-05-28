# scripts/extract_features.py
"""
Extract audio features from a file path:
 - MFCC (40)
 - Chroma (12)
 - Mel spectrogram (128 -> reduced mean)
 - Spectral contrast (7)
 - Tonnetz (6)
Returns 1D numpy vector
"""

import numpy as np
import librosa

def load_audio(path, sr=22050, duration=None, offset=0.0):
    audio, sr = librosa.load(path, sr=sr, duration=duration, offset=offset)
    return audio, sr

def extract_features_from_audio(audio, sr):
    # MFCCs
    mfccs = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=40)
    mfccs_mean = np.mean(mfccs.T, axis=0)  # (40,)

    # Chroma
    stft = np.abs(librosa.stft(audio))
    chroma = librosa.feature.chroma_stft(S=stft, sr=sr)
    chroma_mean = np.mean(chroma.T, axis=0)  # (12,)

    # Mel Spectrogram
    mel = librosa.feature.melspectrogram(y=audio, sr=sr, n_mels=128)
    mel_db = librosa.power_to_db(mel, ref=np.max)
    mel_mean = np.mean(mel_db.T, axis=0)  # (128,)

    # Spectral Contrast
    contrast = librosa.feature.spectral_contrast(S=stft, sr=sr)
    contrast_mean = np.mean(contrast.T, axis=0)  # (7,)

    # Tonnetz (harmonic)
    tonnetz = librosa.feature.tonnetz(y=librosa.effects.harmonic(audio), sr=sr)
    tonnetz_mean = np.mean(tonnetz.T, axis=0)  # (6,)

    # Concatenate (you can reduce mel_mean to a smaller summary if vector gets too large)
    feature_vector = np.hstack([mfccs_mean, chroma_mean, contrast_mean, tonnetz_mean, np.mean(mel_mean)])
    # Note: mel_mean is summarized to its mean to keep vector compact. If you want full mel features,
    # include mel_mean (128 dims) instead of its mean.
    return feature_vector

def extract_features_file(path):
    audio, sr = load_audio(path)
    return extract_features_from_audio(audio, sr)

if __name__ == "__main__":
    import sys
    path = sys.argv[1]
    vec = extract_features_file(path)
    print("Feature vector length:", len(vec))

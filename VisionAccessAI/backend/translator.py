"""
English → Target Language Translator.
Uses Helsinki-NLP MarianMT models if disk space allows.
Falls back to a public translation API if the disk is full.
"""

import os
import requests
import certifi
from typing import Dict

# Fix for common Windows SSL issues
os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()
os.environ['CURL_CA_BUNDLE'] = certifi.where()

_tokenizers = {}
_models = {}

MODEL_NAMES = {
    "hi": "Helsinki-NLP/opus-mt-en-hi",
    "mr": "Helsinki-NLP/opus-mt-en-mr"
}

def translate_via_api(text: str, target_lang: str) -> str:
    """Fallback to Google Translate API when local models cannot be downloaded due to disk space."""
    try:
        url = "https://translate.googleapis.com/translate_a/single"
        params = {
            "client": "gtx",
            "sl": "en",
            "tl": target_lang,
            "dt": "t",
            "q": text
        }
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            translated_text = "".join([segment[0] for segment in data[0]])
            return translated_text
        return f"API Translation failed (Status {response.status_code})"
    except Exception as e:
        return f"Translation Error: {e}"


def translate(text: str, target_lang: str = "hi") -> str:
    """
    Translate English text to the target language using the Google Translate API.
    Provides much higher quality, more natural translations compared to small local models.
    """
    if not text or not text.strip():
        return ""

    if target_lang not in MODEL_NAMES:
        return f"Translation unavailable: unsupported language '{target_lang}'"

    return translate_via_api(text, target_lang)

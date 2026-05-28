"""
Text-to-Speech Engine using Google Text-to-Speech (gTTS).
Supports English and Hindi voice output.
Requires active internet connection.
"""

import io
from gtts import gTTS

# Language code mapping
LANG_CODES = {
    "English": "en",
    "Hindi":   "hi",
    "Marathi": "mr",
    "en":      "en",
    "hi":      "hi",
    "mr":      "mr",
}


def text_to_speech(text: str, language: str = "English") -> bytes | None:
    """
    Convert text to speech audio (MP3 bytes).

    Args:
        text:     The text to convert.
        language: "English" or "Hindi" (or ISO codes "en"/"hi").

    Returns:
        MP3 audio as bytes, or None if conversion fails.
    """
    if not text or not text.strip():
        return None

    lang_code = LANG_CODES.get(language, "en")

    try:
        tts = gTTS(text=text, lang=lang_code, slow=False)
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        return audio_buffer.read()
    except Exception as e:
        print(f"[TTS] Error: {e}")
        return None

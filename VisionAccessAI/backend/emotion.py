"""
Emotion/Mood detection from image captions.
Uses keyword-based analysis on the generated caption text.
"""

from typing import Dict

EMOTION_KEYWORDS: Dict[str, list] = {
    "happy": [
        "smile", "smiling", "laugh", "laughing", "joy", "happy", "fun",
        "party", "celebrate", "birthday", "sunshine", "bright", "cheerful",
        "playful", "excited", "festive", "colorful", "vibrant", "bloom"
    ],
    "sad": [
        "sad", "crying", "cry", "tears", "alone", "lonely", "dark",
        "rain", "gloomy", "melancholy", "empty", "shadow", "grief", "broken"
    ],
    "excited": [
        "jump", "jumping", "run", "running", "sport", "sports", "action",
        "fast", "race", "racing", "energy", "cheer", "concert", "crowd",
        "stadium", "game", "win", "winning"
    ],
    "calm": [
        "peaceful", "serene", "quiet", "calm", "still", "tranquil",
        "nature", "ocean", "sea", "lake", "river", "mountain", "forest",
        "sky", "clouds", "sunset", "sunrise", "meditation", "relax"
    ],
    "romantic": [
        "love", "couple", "heart", "rose", "roses", "kiss", "wedding",
        "together", "embrace", "hug", "candle", "dinner", "romantic",
        "passion", "flower", "flowers", "date", "proposal"
    ],
    "professional": [
        "office", "meeting", "business", "work", "desk", "computer",
        "presentation", "conference", "suit", "team", "corporate",
        "professional", "board", "executive", "strategy"
    ],
    "adventurous": [
        "mountain", "climbing", "hiking", "hike", "travel", "explore",
        "exploration", "adventure", "jungle", "wild", "wilderness",
        "camping", "trail", "peak", "summit", "cliff", "waterfall"
    ],
    "peaceful": [
        "garden", "park", "trees", "leaves", "green", "morning",
        "birds", "quiet", "zen", "minimal", "white", "simple"
    ],
}

EMOTION_CONFIG = {
    "happy":        {"emoji": "😊", "color": "#FFD700", "label": "Happy & Joyful"},
    "sad":          {"emoji": "😢", "color": "#6B8CFF", "label": "Sad & Melancholic"},
    "excited":      {"emoji": "🤩", "color": "#FF6B6B", "label": "Excited & Energetic"},
    "calm":         {"emoji": "😌", "color": "#98D8C8", "label": "Calm & Peaceful"},
    "romantic":     {"emoji": "❤️", "color": "#FF69B4", "label": "Romantic & Warm"},
    "professional": {"emoji": "💼", "color": "#B8A9FF", "label": "Professional & Focused"},
    "adventurous":  {"emoji": "🏔️", "color": "#FFA07A", "label": "Adventurous & Bold"},
    "peaceful":     {"emoji": "🌿", "color": "#90EE90", "label": "Peaceful & Serene"},
    "neutral":      {"emoji": "😐", "color": "#C0C0C0", "label": "Neutral"},
}


def detect_emotion(caption: str) -> Dict:
    """
    Detects the dominant emotion/mood from an image caption.

    Args:
        caption: The generated image caption string.

    Returns:
        A dict with emotion name, emoji, color, label, and confidence.
    """
    caption_lower = caption.lower()
    scores: Dict[str, int] = {}

    for emotion, keywords in EMOTION_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in caption_lower)
        if score > 0:
            scores[emotion] = score

    if not scores:
        config = EMOTION_CONFIG["neutral"]
        return {
            "emotion": "Neutral",
            "emoji": config["emoji"],
            "color": config["color"],
            "label": config["label"],
            "confidence": "Low",
            "score": 0,
        }

    dominant = max(scores, key=scores.get)
    max_score = scores[dominant]
    config = EMOTION_CONFIG[dominant]

    confidence = "High" if max_score >= 3 else ("Medium" if max_score == 2 else "Low")

    return {
        "emotion": dominant.capitalize(),
        "emoji": config["emoji"],
        "color": config["color"],
        "label": config["label"],
        "confidence": confidence,
        "score": max_score,
    }

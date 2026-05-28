"""
OCR Text Extractor using Tesseract via pytesseract.
Extracts any embedded text found in the uploaded image.

Requirements:
  - Tesseract OCR must be installed on the system.
  - Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
  - Default install path: C:\\Program Files\\Tesseract-OCR\\tesseract.exe
"""

import os
import pytesseract
from PIL import Image, ImageFilter, ImageEnhance

# ---- Tesseract path configuration (Windows) ----
_TESSERACT_PATHS = [
    r"C:\Program Files\Tesseract-OCR\tesseract.exe",
    r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    r"C:\Users\Acer\AppData\Local\Programs\Tesseract-OCR\tesseract.exe",
]

def _configure_tesseract():
    """Auto-detect Tesseract installation path on Windows."""
    for path in _TESSERACT_PATHS:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            return True
    return False

_tesseract_available = _configure_tesseract()


def _preprocess_image(image: Image.Image) -> Image.Image:
    """
    Preprocess image for better OCR accuracy:
      - Convert to grayscale
      - Sharpen edges
      - Increase contrast
    """
    img = image.convert("L")  # Grayscale
    img = img.filter(ImageFilter.SHARPEN)
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(2.0)
    return img


def extract_text(image: Image.Image) -> str:
    """
    Extract text from the image using Tesseract OCR.

    Args:
        image: PIL Image object.

    Returns:
        Extracted text string, or a descriptive message if no text / unavailable.
    """
    if not _tesseract_available:
        return (
            "⚠️ Tesseract OCR not installed. "
            "Download from: https://github.com/UB-Mannheim/tesseract/wiki"
        )

    try:
        preprocessed = _preprocess_image(image)

        # Try English + Hindi OCR
        custom_config = r"--oem 3 --psm 6"
        try:
            text = pytesseract.image_to_string(
                preprocessed, lang="eng+hin", config=custom_config
            )
        except pytesseract.TesseractError:
            # Fallback to English only if Hindi lang pack not installed
            text = pytesseract.image_to_string(
                preprocessed, lang="eng", config=custom_config
            )

        text = text.strip()
        # Filter noise (very short results are usually OCR artifacts)
        if not text or len(text) < 3:
            return "No readable text found in image."

        return text

    except Exception as e:
        return f"OCR failed: {str(e)}"

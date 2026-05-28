"""
Image Caption Generator using BLIP (Bootstrapping Language-Image Pre-training).
Model: Salesforce/blip-image-captioning-base

Downloads ~1 GB on first run. Subsequent runs use cached model.
"""

import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image

# Lazy-loaded globals to avoid repeated model loading
_processor: BlipProcessor | None = None
_model: BlipForConditionalGeneration | None = None


def _load_model():
    """Load BLIP model and processor (cached after first load)."""
    global _processor, _model
    if _processor is None:
        print("[Captioner] Loading BLIP model... (first run may take a minute)")
        _processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        _model = BlipForConditionalGeneration.from_pretrained(
            "Salesforce/blip-image-captioning-base"
        )
        _model.eval()
        # Use GPU if available
        device = "cuda" if torch.cuda.is_available() else "cpu"
        _model.to(device)
        print(f"[Captioner] BLIP model loaded on {device}")


def generate_caption(image: Image.Image) -> str:
    """
    Generate an English caption for the given PIL image using BLIP.

    Args:
        image: A PIL Image object (RGB).

    Returns:
        A descriptive English caption string.
    """
    try:
        _load_model()

        device = next(_model.parameters()).device
        
        # Using standard image captioning without forcing long token counts,
        # because forcing small models to write paragraphs causes severe hallucinations.
        inputs = _processor(image.convert("RGB"), return_tensors="pt").to(device)

        with torch.no_grad():
            output = _model.generate(
                **inputs,
                max_new_tokens=100,
                num_beams=7,
                repetition_penalty=1.1,
                early_stopping=True,
            )

        caption = _processor.decode(output[0], skip_special_tokens=True)
            
        return caption.strip().capitalize()
    except Exception as e:
        print(f"[Captioner] Error: {e}")
        return "Image analysis unavailable due to server error or insufficient disk space."

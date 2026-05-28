import os
import certifi
os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()
os.environ['CURL_CA_BUNDLE'] = certifi.where()

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import io
from PIL import Image

# Import the existing modules
from backend.captioner import generate_caption
from backend.emotion import detect_emotion
from backend.ocr_extractor import extract_text
from backend.translator import translate
from backend.tts_engine import text_to_speech

app = FastAPI(title="VisionAccessAI Backend", description="Backend for AI Accessibility Assistant")

class TTSRequest(BaseModel):
    text: str
    language: str = "English"

@app.post("/api/analyze")
async def analyze_image(
    file: UploadFile = File(...)
):
    # Read the image
    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert("RGB")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid image file: {str(e)}")
    
    # 1. Generate Detailed English Description
    en_description = generate_caption(image)
    
    # 2. Extract OCR
    ocr_text = extract_text(image)
    
    # 3. Detect Emotion (from description)
    emotion_data = detect_emotion(en_description)
    
    # 4. Translate to Hindi and Marathi
    hi_description = translate(en_description, "hi")
    mr_description = translate(en_description, "mr")
    
    return {
        "en_description": en_description,
        "hi_description": hi_description,
        "mr_description": mr_description,
        "ocr_text": ocr_text,
        "emotion": emotion_data
    }

@app.post("/api/tts")
async def generate_tts(request: TTSRequest):
    audio_bytes = text_to_speech(request.text, request.language)
    if not audio_bytes:
        raise HTTPException(status_code=500, detail="Failed to generate speech audio")
    
    # Return as streaming response
    return StreamingResponse(io.BytesIO(audio_bytes), media_type="audio/mpeg")

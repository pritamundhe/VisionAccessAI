import streamlit as st
import requests
import io
import json
import base64
from PIL import Image

API_URL = "http://127.0.0.1:8000/api"

st.set_page_config(
    page_title="Vision Access AI",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<style>
    /* Professional Dark Theme */
    .stApp {
        background-color: #0F172A;
        color: #F8FAFC;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #F8FAFC;
        font-weight: 600;
        letter-spacing: -0.025em;
    }
    
    .stFileUploader label {
        font-size: 1rem;
        font-weight: 500;
        color: #94A3B8;
    }
    
    /* Sleek Cards */
    .result-card {
        background: #1E293B;
        border: 1px solid #334155;
        border-radius: 8px;
        padding: 24px;
        margin-bottom: 24px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    }
    
    /* Emotion Tag */
    .emotion-tag {
        font-size: 1.25rem;
        font-weight: 600;
        padding: 12px 24px;
        border-radius: 6px;
        display: inline-flex;
        align-items: center;
        gap: 12px;
        background: #0F172A;
        border: 1px solid #334155;
    }
    
    /* Button Adjustments */
    .stButton>button {
        border-radius: 6px;
        font-weight: 500;
        padding: 12px 24px;
    }
    
    .section-header {
        display: flex;
        align-items: center;
        gap: 10px;
        color: #38BDF8;
        margin-top: 0;
        margin-bottom: 16px;
        font-size: 1.15rem;
        font-weight: 600;
    }
    
    .section-header i {
        font-size: 1.05rem;
    }
</style>
""", unsafe_allow_html=True)


def get_audio(text: str, language: str):
    """Fetch TTS audio from the backend."""
    try:
        response = requests.post(f"{API_URL}/tts", json={"text": text, "language": language})
        if response.status_code == 200:
            return response.content
    except Exception as e:
        st.error(f"Error fetching audio: {e}")
    return None


def main():
    st.markdown("""
        <div style='text-align: center; margin-bottom: 40px;'>
            <h1 style='color: #38BDF8; margin-bottom: 8px;'><i class="fa-solid fa-eye" style="margin-right: 12px;"></i>Vision Access AI</h1>
            <p style='font-size: 1.1rem; color: #94A3B8;'>Enterprise Image Analysis & Accessibility Reader</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1, 2], gap="large")
    
    with col1:
        st.markdown("<div class='section-header'><i class='fa-solid fa-cloud-arrow-up'></i> Upload Media</div>", unsafe_allow_html=True)
        uploaded_file = st.file_uploader("", type=["jpg", "jpeg", "png"], label_visibility="collapsed")
        
        st.markdown("<br><div class='section-header'><i class='fa-solid fa-sliders'></i> Configuration</div>", unsafe_allow_html=True)

        autoplay_lang = st.radio("Autoplay Audio", ["English", "Hindi", "Marathi"], horizontal=True)
        
        if uploaded_file is not None:
            st.markdown("<br>", unsafe_allow_html=True)
            st.image(uploaded_file, caption="Source Media", use_container_width=True, clamp=True)
            st.markdown("<br>", unsafe_allow_html=True)
            
            if st.button("Analyze Image", use_container_width=True, type="primary"):
                with st.spinner("Processing image and extracting visual details..."):
                    try:
                        # Compress the image before sending it to the backend to prevent
                        # FastAPI from trying to write temp files to the full hard drive!
                        img = Image.open(io.BytesIO(uploaded_file.getvalue()))
                        if img.mode != "RGB":
                            img = img.convert("RGB")
                        img.thumbnail((1024, 1024)) # Resize down to max 1024x1024
                        img_byte_arr = io.BytesIO()
                        img.save(img_byte_arr, format='JPEG', quality=85)
                        compressed_bytes = img_byte_arr.getvalue()
                        
                        files = {"file": ("upload.jpg", compressed_bytes, "image/jpeg")}
                        
                        response = requests.post(f"{API_URL}/analyze", files=files)
                        
                        if response.status_code == 200:
                            results = response.json()
                            st.session_state.results = results
                            
                            with st.spinner("Synthesizing multi-lingual audio..."):
                                st.session_state.en_audio = get_audio(results.get("en_description"), "English")
                                st.session_state.hi_audio = get_audio(results.get("hi_description"), "Hindi")
                                st.session_state.mr_audio = get_audio(results.get("mr_description"), "Marathi")
                                
                            st.session_state.trigger_autoplay = autoplay_lang
                        else:
                            st.error(f"Backend Error: {response.status_code} - {response.text}")
                    
                    except Exception as e:
                        st.error(f"Connection Error: {e}")

    with col2:
        if uploaded_file is not None and "results" in st.session_state:
            results = st.session_state.results
            
            # --- Autoplay Logic ---
            if st.session_state.get("trigger_autoplay"):
                lang = st.session_state.trigger_autoplay
                st.session_state.trigger_autoplay = None 
                
                audio_to_play = None
                if lang == "English":
                    audio_to_play = st.session_state.en_audio
                elif lang == "Hindi":
                    audio_to_play = st.session_state.hi_audio
                elif lang == "Marathi":
                    audio_to_play = st.session_state.mr_audio
                
                if audio_to_play:
                    b64 = base64.b64encode(audio_to_play).decode()
                    md = f'<audio autoplay="true"><source src="data:audio/mp3;base64,{b64}" type="audio/mp3"></audio>'
                    st.markdown(md, unsafe_allow_html=True)
            
            # --- Emotion Section ---
            emotion = results.get("emotion", {})
            st.markdown(
                f"""
                <div class="result-card" style="text-align: center;">
                    <div class="section-header" style="justify-content: center; margin-bottom: 20px;"><i class="fa-solid fa-face-smile"></i> Visual Mood</div>
                    <div class="emotion-tag" style="color: {emotion.get('color', '#fff')};">
                        {emotion.get('label', 'Neutral')}
                    </div>
                </div>
                """, unsafe_allow_html=True
            )
            
            # --- Detailed Descriptions Section ---
            st.markdown("<div class='result-card'>", unsafe_allow_html=True)
            st.markdown("<div class='section-header'><i class='fa-solid fa-align-left'></i> Detailed Visual Description</div>", unsafe_allow_html=True)
            
            tab1, tab2, tab3 = st.tabs(["English", "Hindi", "Marathi"])
            
            with tab1:
                st.markdown("<div style='margin-top: 16px;'></div>", unsafe_allow_html=True)
                st.info(results.get("en_description"))
                
                if st.session_state.get("en_audio"):
                    st.markdown("<div style='margin-top: 16px; margin-bottom: 8px;'><i class='fa-solid fa-volume-high' style='color:#94A3B8; margin-right:8px;'></i><span style='color:#94A3B8; font-size:0.9rem;'>Audio Playback</span></div>", unsafe_allow_html=True)
                    st.audio(st.session_state.en_audio, format="audio/mp3")
                            
            with tab2:
                st.markdown("<div style='margin-top: 16px;'></div>", unsafe_allow_html=True)
                st.info(results.get("hi_description"))
                
                if st.session_state.get("hi_audio"):
                    st.markdown("<div style='margin-top: 16px; margin-bottom: 8px;'><i class='fa-solid fa-volume-high' style='color:#94A3B8; margin-right:8px;'></i><span style='color:#94A3B8; font-size:0.9rem;'>Audio Playback</span></div>", unsafe_allow_html=True)
                    st.audio(st.session_state.hi_audio, format="audio/mp3")
                    
            with tab3:
                st.markdown("<div style='margin-top: 16px;'></div>", unsafe_allow_html=True)
                st.info(results.get("mr_description"))
                
                if st.session_state.get("mr_audio"):
                    st.markdown("<div style='margin-top: 16px; margin-bottom: 8px;'><i class='fa-solid fa-volume-high' style='color:#94A3B8; margin-right:8px;'></i><span style='color:#94A3B8; font-size:0.9rem;'>Audio Playback</span></div>", unsafe_allow_html=True)
                    st.audio(st.session_state.mr_audio, format="audio/mp3")
            
            st.markdown("</div>", unsafe_allow_html=True)
            
            # --- OCR Section ---
            ocr_text = results.get("ocr_text", "")
            if ocr_text and "No readable text" not in ocr_text and "⚠️" not in ocr_text:
                st.markdown("<div class='result-card'>", unsafe_allow_html=True)
                st.markdown("<div class='section-header'><i class='fa-solid fa-font'></i> Extracted Text (OCR)</div>", unsafe_allow_html=True)
                st.success(ocr_text)
                st.markdown("</div>", unsafe_allow_html=True)
            
        elif not uploaded_file:
            st.info("Please upload an image to begin the analysis.")

if __name__ == "__main__":
    main()

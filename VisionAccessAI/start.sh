#!/bin/bash
# Start the FastAPI backend in the background
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 &

# Start the Streamlit frontend
python -m streamlit run frontend/app.py --server.port 7860 --server.address 0.0.0.0

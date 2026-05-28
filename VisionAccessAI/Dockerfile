FROM python:3.10-slim

# Install system dependencies (needed for OCR and OpenCV)
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libtesseract-dev \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Expose ports (7860 is default for Hugging Face Spaces)
EXPOSE 7860
EXPOSE 8000

# Make start script executable
RUN chmod +x start.sh

# Run both services
CMD ["./start.sh"]

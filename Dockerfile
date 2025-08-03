# Use a GPU-compatible base image
FROM nvidia/cuda:11.8.0-runtime-ubuntu22.04

# Install core dependencies
RUN apt update && apt install -y \
    python3 python3-pip git libgl1 libglib2.0-0 curl

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt

# Copy your app code
COPY app ./app

# Entrypoint for FastAPI or CLI
CMD ["python3", "app/batch_ocr.py"]

# Use Python base image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git curl build-essential && \
    rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the whole app
COPY . .

# Expose port for Render
EXPOSE 8000

# Start the app (adjust if you’re using FastAPI/Flask/Gradio)
CMD ["python", "app.py"]

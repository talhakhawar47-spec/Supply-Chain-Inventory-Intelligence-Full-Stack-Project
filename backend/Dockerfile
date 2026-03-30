# Backend image for FastAPI served by Uvicorn.
FROM python:3.10-slim

WORKDIR /app

# Install Python dependencies first for build cache efficiency.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code after dependency installation.
COPY . .

EXPOSE 5000

# Start Uvicorn for standard production HTTP serving.
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "5000"]

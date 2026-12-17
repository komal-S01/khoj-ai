# Khoj AI backend (FastAPI + InsightFace)
# Works on Hugging Face Spaces (Docker), Render, Railway, or any Docker host.
FROM python:3.10-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential g++ libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /code
COPY app/requirements.txt app/requirements.txt
RUN pip install --no-cache-dir -r app/requirements.txt

# Only the code + precomputed embeddings are needed at runtime (not the gallery photos)
COPY app/*.py app/
COPY app/api app/api
COPY app/core app/core
COPY app/ml app/ml
COPY app/utils app/utils
COPY app/gallery/face_embeddings.npy app/gallery/metadata.json app/gallery/

# Download the InsightFace models at build time so startup is fast
RUN python -c "from app.api.face_routes import app" || true
RUN chmod -R 777 /code

ENV PORT=7860
EXPOSE 7860
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT}"]

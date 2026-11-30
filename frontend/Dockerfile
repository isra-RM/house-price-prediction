
FROM --platform=$BUILDPLATFORM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Install uv and project dependencies
COPY pyproject.toml uv.lock ./

RUN pip install --no-cache-dir uv \
    && uv pip install --system .

# Copy frontend application
COPY frontend/ ./frontend/

# Copy datasets required by frontend
COPY data/processed/ ./data/processed/

# Streamlit configuration
ENV STREAMLIT_SERVER_PORT=8501 \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0 \
    STREAMLIT_SERVER_BASEURLPATH=/dashboard \
    STREAMLIT_BROWSER_GATHERUSAGESTATS=false

# Backend API endpoint (override in Docker Compose)
ENV API_URL=http://backend:8000

EXPOSE 8501

ENTRYPOINT ["streamlit", "run", "frontend/app.py"]

CMD ["--server.port=8501", \
     "--server.address=0.0.0.0", \
     "--server.baseUrlPath=/dashboard"]

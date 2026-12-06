FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_LINK_MODE=copy \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app

RUN pip install --no-cache-dir uv
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY frontend/ ./frontend/
COPY data/processed/ ./data/processed/

ENV STREAMLIT_BROWSER_GATHERUSAGESTATS=false \
    API_URL=http://backend:8000

EXPOSE 8501

ENTRYPOINT ["streamlit", "run", "frontend/app.py"]
CMD ["--server.port=8501", "--server.address=0.0.0.0", "--server.baseUrlPath=/dashboard"]
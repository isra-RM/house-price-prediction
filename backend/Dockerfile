FROM python:3.11-slim

# Python configuration
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

# Project root inside the container
WORKDIR /app

# Install uv
RUN pip install --no-cache-dir uv

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install production dependencies
RUN uv sync --frozen --no-dev --no-install-project

# Copy application and ML code
COPY backend/ ./backend/
COPY src/ ./src/
COPY artifacts/models/ ./artifacts/models/
COPY data/ ./data/

# Expose FastAPI port
EXPOSE 8000

# Start FastAPI from the project root
CMD ["uv", "run", "--no-sync", "uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
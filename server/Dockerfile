FROM python:3.11-slim

# Install uv (package manager) + system deps for tesseract
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    tesseract-ocr \
    libtesseract-dev \
    build-essential \
    gcc \
    libglib2.0-0 \
 && rm -rf /var/lib/apt/lists/* \
 && curl -LsSf https://astral.sh/uv/install.sh | sh

ENV PATH="/root/.cargo/bin:/root/.local/bin:${PATH}"

WORKDIR /code

# Copy pyproject.toml and install deps
COPY pyproject.toml ./
RUN uv sync --frozen

# Copy app
COPY ./app ./app

ENV PYTHONUNBUFFERED=1

CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

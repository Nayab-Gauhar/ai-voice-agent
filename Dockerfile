FROM ghcr.io/astral-sh/uv:0.12.23-python3.14-trixie-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    PYTHONPATH=/app/src \
    PATH="/app/.venv/bin:$PATH" \
    GMAIL_CREDENTIALS_PATH=/data/credentials.json \
    GMAIL_TOKEN_PATH=/data/token.json

# Copy dependency metadata first to improve build caching
COPY pyproject.toml uv.lock .python-version README.md ./

# Install locked dependencies
RUN uv sync --frozen --no-dev --no-install-project

# Copy application source
COPY src ./src

# Install the project itself
RUN uv sync --frozen --no-dev

EXPOSE 8000

CMD ["sh", "-c", "exec uv run --no-sync uvicorn ai_voice_agent.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
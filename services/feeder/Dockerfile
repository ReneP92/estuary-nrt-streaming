FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml uv.lock* /app/

RUN pip install --no-cache-dir uv \
  && uv sync --frozen --no-dev

COPY src /app/src

ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONPATH=/app/src
ENV PYTHONUNBUFFERED=1

CMD ["python", "-m", "feeder.main"]

FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml uv.lock* /app/

RUN pip install --no-cache-dir uv \
  && uv sync --frozen --no-dev

COPY src /app/src

ENV PYTHONPATH=/app/src

CMD ["python", "-m", "feeder.main"]

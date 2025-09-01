FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app
COPY pyproject.toml /app/
COPY README.md /app/
RUN pip install --upgrade pip && pip install -e .

COPY src /app/src
COPY LICENSE /app/
RUN mkdir -p /app/data /app/docs

EXPOSE 8000
CMD ["uvicorn", "src.app.main:create_app", "--host", "0.0.0.0", "--port", "8000"]

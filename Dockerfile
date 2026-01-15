FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libpq-dev build-essential git \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml /app/
COPY . /app/


RUN pip install --upgrade pip setuptools wheel \
    && pip install --no-cache-dir .

CMD ["python", "-u", "src/main.py"]

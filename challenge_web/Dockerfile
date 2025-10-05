FROM python:3.11-slim
WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

COPY requirements.txt .

# Install build dependencies required by some Python packages (psycopg2, cryptography, etc.)
RUN apt-get update \
	&& apt-get install -y --no-install-recommends \
	   build-essential \
	   gcc \
	   libpq-dev \
	   libffi-dev \
	   libssl-dev \
	   ca-certificates \
	   curl \
	&& rm -rf /var/lib/apt/lists/*

# Upgrade pip, setuptools and wheel first to improve package builds
RUN pip install --upgrade pip setuptools wheel

RUN pip install --no-cache-dir -r requirements.txt

COPY . .
EXPOSE 8000
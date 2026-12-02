
FROM python:3.12-alpine

LABEL maintainer="devops-team"
LABEL description="Employee Management REST API"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Upgrade OS packages to available patched versions
RUN apk upgrade --no-cache

# Create non-root user and group
RUN addgroup -S -g 10001 appgroup \
    && adduser -S -D -H -u 10001 \
       -G appgroup appuser

# Install application dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY --chown=appuser:appgroup app.py .

# Run application as non-root user
USER 10001:10001

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=3)"]

CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "1", "--access-logfile", "-", "app:app"]

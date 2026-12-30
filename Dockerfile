FROM python:3.12-slim

LABEL org.opencontainers.image.title="Umber Finch Check" \
      org.opencontainers.image.description="Read-only local diagnostic scanner for Claude Desktop traces." \
      org.opencontainers.image.source="https://github.com/HamidYaraliOfficial/umber-finch-check" \
      org.opencontainers.image.licenses="Apache-2.0"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY umber_finch_check.py /app/umber_finch_check.py

ENTRYPOINT ["python", "/app/umber_finch_check.py"]

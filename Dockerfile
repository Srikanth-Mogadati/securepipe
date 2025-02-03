FROM python:3.11-slim

# Create non-root user (security best practice)
RUN addgroup --system appgroup && \
    adduser --system --ingroup appgroup appuser

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/

# Switch to non-root user
USER appuser

EXPOSE 5000

CMD ["python", "-m", "app"]

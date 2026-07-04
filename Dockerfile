FROM python:3.12-slim

# Prevent Python from writing pyc files and buffering stdout/stderr.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

# Create a non-root user for running the application.
RUN useradd --create-home appuser

# Copy source code into the image.
WORKDIR /app
COPY src/ /app/src/

# Ensure the non-root user owns the application files.
RUN chown -R appuser:appuser /app

USER appuser

# Set the container entry point to the standings CLI.
ENTRYPOINT ["python", "-m", "standings"]

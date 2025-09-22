# Use Python slim image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy backend code
COPY backend/ /app

# Install dependencies
RUN pip install --no-cache-dir \
    fastapi \
    uvicorn \
    pymongo \
    dnspython \
    pydantic \
    requests \
    beautifulsoup4 \
    selenium \
    webdriver-manager

# Expose FastAPI port
EXPOSE 8000

# Run FastAPI app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

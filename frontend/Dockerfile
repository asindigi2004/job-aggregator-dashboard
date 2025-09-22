# Use Python slim image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy frontend code
COPY frontend/ /app

# Install dependencies
RUN pip install --no-cache-dir \
    streamlit \
    pandas \
    pymongo \
    plotly \
    selenium \
    webdriver-manager

# Expose Streamlit port
EXPOSE 8501

# Run Streamlit app
CMD ["streamlit", "run", "dashboard.py", "--server.port=8501", "--server.address=0.0.0.0"]

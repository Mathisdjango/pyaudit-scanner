FROM python:3.9-slim

# Set environment variables to avoid interactive prompts during installation
ENV DEBIAN_FRONTEND=noninteractive

WORKDIR /app

# Install system dependencies (nmap is required for python-nmap)
RUN apt-get update && \
    apt-get install -y --no-install-recommends nmap && \
    rm -rf /var/lib/apt/lists/*

# Copy requirements and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY pyaudit.py .

# Define the entrypoint to run the script
ENTRYPOINT ["python", "pyaudit.py"]
# Provide a default argument (can be overridden)
CMD ["--help"]

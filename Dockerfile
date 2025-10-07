# Lightweight Python image
FROM python:3.12-slim

# Install graphviz system package required by 'diagrams'
RUN apt-get update \
 && apt-get install -y --no-install-recommends graphviz \
 && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# Workdir where we mount our project
WORKDIR /app

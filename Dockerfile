FROM python:3.12-slim

WORKDIR /app

# Copy project files
COPY pyproject.toml .
COPY server.py .
COPY ideas_store.py .

# Install dependencies
RUN pip install --no-cache-dir -e .

# Create data directory
RUN mkdir -p /app/data

# Run the MCP server with stdio transport
CMD ["python", "server.py"]

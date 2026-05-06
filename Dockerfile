FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install runtime dependencies
RUN pip install --no-cache-dir Flask

# Copy application files
COPY app.py ./
COPY static ./static
COPY templates ./templates

# Expose the port the app listens on
EXPOSE 5001

# Use a non-root user for security (optional)
USER 1000:1000

# Run the Flask app
CMD ["python", "app.py"]

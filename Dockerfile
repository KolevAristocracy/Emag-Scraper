# Use lightweight Python image
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Copy requirements first for caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright and its browsers
RUN pip install --no-cache-dir playwright \
    && playwright install --with-deps chromium

# Copy the rest of the project
COPY . .

# Run the scraper
CMD ["python", "emag_scraper_project/main.py"]

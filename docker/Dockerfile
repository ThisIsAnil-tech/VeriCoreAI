# Use official Microsoft Playwright base image containing pre-installed browsers
FROM mcr.microsoft.com/playwright/python:v1.40.0-focal

# Set working directory
WORKDIR /app

# Prevent Python from writing pyc files to disc
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copy project requirements
COPY requirements/base.txt ./requirements/base.txt
COPY requirements/prod.txt ./requirements/prod.txt

# Install packages
RUN pip install --no-cache-dir -r requirements/prod.txt

# Copy project files
COPY . .

# Install editable package namespace
RUN pip install -e .

# Create reports and screenshots folders
RUN mkdir -p reports/html-reports reports/allure-results reports/logs screenshots downloads

# Default execution runs all tests using Playwright Chromium in headless mode
CMD ["pytest", "--driver-type=playwright", "--browser=chrome", "--headless=true"]

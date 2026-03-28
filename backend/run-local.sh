#!/bin/bash

set -e

echo "Starting Resume Gap Analyzer Backend (Local Development)..."

# Check if Maven is installed
if ! command -v mvn &> /dev/null; then
    echo "Maven is not installed. Please install Maven 3.9.0 or later."
    exit 1
fi

# Set development profile
export SPRING_PROFILES_ACTIVE=dev

# Run the application
echo "Starting Spring Boot application on http://localhost:8080"
echo "Swagger UI: http://localhost:8080/swagger-ui.html"
echo "API Docs: http://localhost:8080/v3/api-docs"
echo ""
echo "Press Ctrl+C to stop the application"
echo ""

mvn spring-boot:run

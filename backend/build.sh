#!/bin/bash

set -e

echo "Building Resume Gap Analyzer Backend..."

# Check if Maven is installed
if ! command -v mvn &> /dev/null; then
    echo "Maven is not installed. Please install Maven 3.9.0 or later."
    exit 1
fi

# Display Java version
echo "Java version:"
java -version

# Display Maven version
echo "Maven version:"
mvn --version

# Clean and build
echo "Cleaning previous builds..."
mvn clean

echo "Downloading dependencies..."
mvn dependency:resolve

echo "Running tests..."
mvn test

echo "Building JAR..."
mvn package -DskipTests

echo "Build completed successfully!"
echo "JAR file location: target/resume-gap-analyzer-1.0.0.jar"

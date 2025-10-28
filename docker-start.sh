#!/bin/bash

# Quick start script for Medicine Conflict Checker API with Docker

set -e

echo "=========================================="
echo "Medicine Conflict Checker API - Docker Setup"
echo "=========================================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Error: Docker is not installed."
    echo "Please install Docker from: https://docs.docker.com/get-docker/"
    exit 1
fi

echo "✓ Docker is installed"

# Check if Docker Compose is available
if ! docker compose version &> /dev/null; then
    echo "❌ Error: Docker Compose is not available."
    echo "Please install Docker Compose v2"
    exit 1
fi

echo "✓ Docker Compose is available"
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from .env.example..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo "✓ Created .env file"
        echo ""
        echo "⚠️  IMPORTANT: Please edit .env and add your GOOGLE_API_KEY"
        echo "   Get your API key from: https://makersuite.google.com/app/apikey"
        echo ""
        read -p "Press Enter after you've added your API key to .env..."
    else
        echo "❌ Error: .env.example not found"
        exit 1
    fi
fi

# Check if GOOGLE_API_KEY is set in .env
if ! grep -q "GOOGLE_API_KEY=.\+" .env; then
    echo "⚠️  Warning: GOOGLE_API_KEY appears to be empty in .env"
    echo "   The application will not work without a valid API key."
    echo ""
    read -p "Continue anyway? (y/N) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Aborted. Please add your GOOGLE_API_KEY to .env and try again."
        exit 1
    fi
fi

echo ""
echo "Building and starting the application..."
echo ""

# Build and start the container
docker compose up -d --build

echo ""
echo "=========================================="
echo "✓ Application is starting!"
echo "=========================================="
echo ""
echo "Access points:"
echo "  • API Documentation: http://localhost:5001/api/docs"
echo "  • Health Check:      http://localhost:5001/health"
echo ""
echo "Useful commands:"
echo "  • View logs:    docker compose logs -f"
echo "  • Stop:         docker compose down"
echo "  • Restart:      docker compose restart"
echo ""
echo "Waiting for application to be ready..."

# Wait for the application to be healthy
max_attempts=30
attempt=0
while [ $attempt -lt $max_attempts ]; do
    if curl -sf http://localhost:5001/health > /dev/null 2>&1; then
        echo ""
        echo "✓ Application is ready!"
        echo "  Visit http://localhost:5001/api/docs to get started"
        exit 0
    fi
    attempt=$((attempt + 1))
    echo -n "."
    sleep 2
done

echo ""
echo "⚠️  Application did not become ready within expected time."
echo "   Check logs with: docker compose logs -f"
exit 1

#!/bin/bash

# Docker management script for Michael Feagins Portfolio Website

echo "🚀 Michael Feagins Portfolio Website - Docker Management"
echo "========================================================"

case "$1" in
    "build")
        echo "📦 Building Docker image..."
        docker build -t michael-feagins-website .
        echo "✅ Build complete!"
        ;;
    "run")
        echo "🏃 Starting container..."
        docker run -d \
            --name michael-feagins-website \
            -p 5000:5000 \
            -v $(pwd)/data:/app/data \
            -v $(pwd)/static:/app/static \
            michael-feagins-website
        echo "✅ Container started! Visit http://localhost:5000"
        ;;
    "stop")
        echo "🛑 Stopping container..."
        docker stop michael-feagins-website
        echo "✅ Container stopped!"
        ;;
    "remove")
        echo "🗑️ Removing container..."
        docker rm michael-feagins-website
        echo "✅ Container removed!"
        ;;
    "logs")
        echo "📋 Showing container logs..."
        docker logs -f michael-feagins-website
        ;;
    "shell")
        echo "🐚 Opening shell in container..."
        docker exec -it michael-feagins-website /bin/bash
        ;;
    "compose-up")
        echo "🐳 Starting with Docker Compose..."
        docker-compose up -d
        echo "✅ Services started! Visit http://localhost:5000"
        ;;
    "compose-down")
        echo "🐳 Stopping Docker Compose services..."
        docker-compose down
        echo "✅ Services stopped!"
        ;;
    "compose-logs")
        echo "📋 Showing Docker Compose logs..."
        docker-compose logs -f
        ;;
    "clean")
        echo "🧹 Cleaning up Docker resources..."
        docker-compose down
        docker rmi michael-feagins-website
        echo "✅ Cleanup complete!"
        ;;
    *)
        echo "Usage: $0 {build|run|stop|remove|logs|shell|compose-up|compose-down|compose-logs|clean}"
        echo ""
        echo "Commands:"
        echo "  build         - Build the Docker image"
        echo "  run           - Run the container"
        echo "  stop          - Stop the container"
        echo "  remove        - Remove the container"
        echo "  logs          - Show container logs"
        echo "  shell         - Open shell in container"
        echo "  compose-up    - Start with Docker Compose"
        echo "  compose-down  - Stop Docker Compose services"
        echo "  compose-logs  - Show Docker Compose logs"
        echo "  clean         - Clean up all Docker resources"
        ;;
esac

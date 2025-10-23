# Docker Setup for Michael Feagins Portfolio Website

This document explains how to run the portfolio website using Docker containers.

## Prerequisites

- Docker Desktop installed on your system
- Docker Compose (usually included with Docker Desktop)

## Quick Start

### Option 1: Using Docker Compose (Recommended)

```bash
# Build and start the application
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the application
docker-compose down
```

### Option 2: Using Docker Commands

```bash
# Build the image
docker build -t michael-feagins-website .

# Run the container
docker run -d --name michael-feagins-website -p 5000:5000 michael-feagins-website

# View logs
docker logs -f michael-feagins-website

# Stop the container
docker stop michael-feagins-website
```

### Option 3: Using Helper Scripts

#### Windows
```cmd
# Build the image
docker-run.bat build

# Start with Docker Compose
docker-run.bat compose-up

# View logs
docker-run.bat compose-logs

# Stop services
docker-run.bat compose-down
```

#### Linux/Mac
```bash
# Make script executable (first time only)
chmod +x docker-run.sh

# Build the image
./docker-run.sh build

# Start with Docker Compose
./docker-run.sh compose-up

# View logs
./docker-run.sh compose-logs

# Stop services
./docker-run.sh compose-down
```

## Accessing the Website

Once the container is running, visit:
- **Local**: http://localhost:5000
- **Network**: http://your-ip-address:5000

## Features

### Data Persistence
- Database files are stored in a `./data` directory
- Static files (images, CSS) are mounted from `./static`
- Data persists between container restarts

### Health Checks
- Built-in health checks ensure the application is running
- Automatic restart if the application fails

### Security
- Runs as non-root user inside container
- Minimal attack surface with slim Python image

## Container Management

### Viewing Logs
```bash
# Docker Compose
docker-compose logs -f

# Docker
docker logs -f michael-feagins-website
```

### Accessing Container Shell
```bash
# Docker Compose
docker-compose exec website /bin/bash

# Docker
docker exec -it michael-feagins-website /bin/bash
```

### Updating the Application
```bash
# Stop services
docker-compose down

# Rebuild image
docker-compose build

# Start services
docker-compose up -d
```

## Environment Variables

You can customize the application using environment variables:

```yaml
# In docker-compose.yml
environment:
  - FLASK_ENV=production
  - FLASK_APP=app.py
  - PORT=5000
  - HOST=0.0.0.0
```

## Troubleshooting

### Container Won't Start
1. Check if port 5000 is already in use
2. View logs: `docker-compose logs`
3. Check Docker Desktop is running

### Database Issues
1. Remove the `./data` directory to reset database
2. Restart the container

### Permission Issues (Linux/Mac)
```bash
# Fix ownership of data directory
sudo chown -R $USER:$USER ./data
```

## Production Deployment

For production deployment, consider:

1. **Use a reverse proxy** (nginx, Apache)
2. **Set up SSL/TLS** certificates
3. **Use environment-specific configurations**
4. **Set up monitoring and logging**
5. **Use Docker secrets** for sensitive data

### Example Production docker-compose.yml
```yaml
version: '3.8'
services:
  website:
    build: .
    ports:
      - "80:5000"
    environment:
      - FLASK_ENV=production
    restart: always
    volumes:
      - ./data:/app/data
      - ./static:/app/static
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/"]
      interval: 30s
      timeout: 10s
      retries: 3
```

## Clean Up

To remove all Docker resources:
```bash
# Using helper script
docker-run.bat clean  # Windows
./docker-run.sh clean  # Linux/Mac

# Or manually
docker-compose down
docker rmi michael-feagins-website
docker system prune -f
```

## Support

If you encounter issues:
1. Check the logs first
2. Ensure Docker Desktop is running
3. Verify port 5000 is available
4. Check file permissions on mounted volumes

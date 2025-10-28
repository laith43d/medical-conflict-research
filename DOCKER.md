# Docker Deployment Guide

This guide explains how to deploy the Medicine Conflict Checker API using Docker.

## Prerequisites

- Docker installed (version 20.10 or later) with Docker Compose v2
- Google AI Studio API key

> **Note:** This guide uses Docker Compose v2 syntax (`docker compose` without hyphen). If you have the older standalone docker-compose, replace `docker compose` with `docker-compose` in all commands.

## Quick Start with Docker Compose (Recommended)

### Automated Setup (Easiest)

Use the provided quick start script:

```bash
./docker-start.sh
```

This script will:
- Check Docker installation
- Create `.env` from template if needed
- Validate your configuration
- Build and start the container
- Wait for the application to be ready

### Manual Setup

1. **Set up your environment variables:**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your Google API key:
   ```
   GOOGLE_API_KEY=your-api-key-here
   ```

2. **Build and run the container:**
   ```bash
   docker compose up -d
   ```

3. **Access the API:**
   - API Documentation: http://localhost:5001/api/docs
   - Health Check: http://localhost:5001/health

4. **View logs:**
   ```bash
   docker compose logs -f
   ```

5. **Stop the container:**
   ```bash
   docker compose down
   ```

## Manual Docker Commands

### Build the Docker Image

```bash
docker build -t medicine-conflict-checker:latest .
```

### Run the Container

```bash
docker run -d \
  --name medicine-conflict-checker \
  -p 5001:5001 \
  -e GOOGLE_API_KEY=your-api-key-here \
  medicine-conflict-checker:latest
```

Or using an environment file:

```bash
docker run -d \
  --name medicine-conflict-checker \
  -p 5001:5001 \
  --env-file .env \
  medicine-conflict-checker:latest
```

### View Logs

```bash
docker logs -f medicine-conflict-checker
```

### Stop the Container

```bash
docker stop medicine-conflict-checker
docker rm medicine-conflict-checker
```

## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_API_KEY` | Your Google AI Studio API key | Yes |

### Port Configuration

By default, the application runs on port 5001. To change the exposed port:

**Docker Compose:**
```yaml
ports:
  - "8080:5001"  # Expose on host port 8080
```

**Docker CLI:**
```bash
docker run -d -p 8080:5001 ...
```

## Health Check

The container includes a built-in health check that monitors the `/health` endpoint every 30 seconds. You can check the health status with:

```bash
docker inspect --format='{{.State.Health.Status}}' medicine-conflict-checker
```

## Security Best Practices

1. **Never commit your API key:** The `.env` file is in `.gitignore` to prevent accidental commits.

2. **Use secrets management:** In production, use Docker secrets or environment-specific secret management:
   ```bash
   echo "your-api-key" | docker secret create google_api_key -
   ```

3. **Run as non-root:** The Dockerfile already configures the container to run as a non-root user (`appuser`).

4. **Network isolation:** In production, use Docker networks to isolate the container:
   ```bash
   docker network create medicine-api-network
   docker run --network medicine-api-network ...
   ```

## Production Deployment

### Using Docker Compose with Environment-Specific Configs

Create a `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  medicine-conflict-checker:
    build:
      context: .
      dockerfile: Dockerfile
    restart: always
    ports:
      - "5001:5001"
    environment:
      - GOOGLE_API_KEY=${GOOGLE_API_KEY}
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
    deploy:
      resources:
        limits:
          cpus: '1.0'
          memory: 512M
        reservations:
          cpus: '0.5'
          memory: 256M
```

Deploy with:
```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

### Using a Reverse Proxy (Nginx)

For production, it's recommended to use a reverse proxy like Nginx:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## Troubleshooting

### Container won't start

Check logs for errors:
```bash
docker logs medicine-conflict-checker
```

### API key not working

Verify the environment variable is set:
```bash
docker exec medicine-conflict-checker env | grep GOOGLE_API_KEY
```

### Port already in use

Change the host port in docker-compose.yml or use a different port:
```bash
docker compose down
# Edit docker-compose.yml to change port
docker compose up -d
```

### Container health check failing

Test the health endpoint manually:
```bash
curl http://localhost:5001/health
```

## Updating the Application

1. Pull the latest code:
   ```bash
   git pull
   ```

2. Rebuild and restart:
   ```bash
   docker compose down
   docker compose build --no-cache
   docker compose up -d
   ```

## Monitoring

### View Container Stats

```bash
docker stats medicine-conflict-checker
```

### Export Logs

```bash
docker logs medicine-conflict-checker > app.log 2>&1
```

## Clean Up

Remove everything (container, image, volumes):
```bash
docker compose down -v
docker rmi medicine-conflict-checker:latest
```

## Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Google AI Studio](https://makersuite.google.com/app/apikey)

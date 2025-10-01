# Docker Deployment Guide

## Deploy menggunakan Docker

### 1. Install Docker

```bash
# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo apt install docker-compose

# Add user to docker group
sudo usermod -aG docker $USER
```

### 2. Build dan Run

```bash
# Build image
docker build -t koi-grade:latest .

# Run container
docker run -d \
  --name koi-grade \
  -p 8501:8501 \
  --restart unless-stopped \
  koi-grade:latest

# Check logs
docker logs -f koi-grade
```

### 3. Menggunakan Docker Compose

```bash
# Start services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild and restart
docker-compose up -d --build
```

### 4. Update Aplikasi

```bash
# Pull changes
git pull

# Rebuild
docker-compose up -d --build

# Clean old images
docker image prune -f
```

### 5. Useful Docker Commands

```bash
# List containers
docker ps -a

# Stop container
docker stop koi-grade

# Start container
docker start koi-grade

# Remove container
docker rm koi-grade

# View logs
docker logs koi-grade -f

# Execute command in container
docker exec -it koi-grade bash

# Check resource usage
docker stats
```

## Nginx Configuration untuk Docker

Create `nginx.conf`:

```nginx
upstream streamlit {
    server koi-grade:8501;
}

server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://streamlit;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_read_timeout 86400;
    }

    location /_stcore/stream {
        proxy_pass http://streamlit/_stcore/stream;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_read_timeout 86400;
    }
}
```

## Environment Variables

Create `.env` file:

```env
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
STREAMLIT_SERVER_HEADLESS=true
```

## Backup Docker Volumes

```bash
# Backup
docker run --rm \
  --volumes-from koi-grade \
  -v $(pwd):/backup \
  alpine tar czf /backup/backup.tar.gz /app/data /app/models

# Restore
docker run --rm \
  --volumes-from koi-grade \
  -v $(pwd):/backup \
  alpine tar xzf /backup/backup.tar.gz
```

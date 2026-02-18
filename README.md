# Flask + Redis Docker Application

## Project Overview
This project demonstrates a containerized web application using Flask (Python) and Redis for caching and session management. The application showcases a modern microservices architecture with persistent data storage and inter-container communication.

## System Information
- **Hostname:** docker01-alejandra
- **OS:** Ubuntu 24.04 LTS
- **Domain:** alejandra.local
- **Host IP:** 10.0.5.12

## Architecture
This application consists of two main components:

### 1. Flask Web Application (Python)
- Modern Python web framework
- Serves dynamic web pages
- Connects to Redis for data persistence
- Runs on port 8080 (external) → 5000 (internal)

### 2. Redis Cache Service
- In-memory data store
- Provides fast caching and session storage
- Persistent data with append-only file (AOF)
- Runs on port 6379

Both containers communicate via a custom Docker bridge network (`app-network`) and use persistent volumes for data storage.

## Key Features
- **Visitor Counter:** Tracks total page visits using Redis
- **Data Persistence:** Redis data survives container restarts
- **Health Checks:** Ensures Redis is ready before Flask starts
- **Custom Networking:** Isolated bridge network for container communication
- **Hot Reload:** Code changes reflect immediately during development

## Prerequisites
- Docker (version 20.10+)
- Docker Compose (version 2.0+)
- Git

## Configuration Files

### app.py
The Flask application that:
- Connects to Redis cache
- Implements visitor counter functionality
- Displays application statistics
- Provides interactive web interface

[View app.py](https://github.com/aljimenez28/flask-redis-docker/blob/main/app.py)

### Dockerfile
Custom Python image configuration:
- Based on Python 3.11 slim image
- Installs Flask and Redis client
- Sets up application environment
- Exposes port 5000

[View Dockerfile](https://github.com/aljimenez28/flask-redis-docker/blob/main/Dockerfile)

### docker-compose.yml
Orchestration configuration defining:
- **Services:** Flask web app and Redis cache
- **Networks:** Custom bridge network for inter-container communication
- **Volumes:** Persistent storage for Redis data
- **Health Checks:** Ensures Redis is ready before Flask starts
- **Dependencies:** Flask depends on healthy Redis service

[View docker-compose.yml](https://github.com/aljimenez28/flask-redis-docker/blob/main/docker-compose.yml)

### requirements.txt
Python dependencies:
- Flask 3.0.0 (web framework)
- redis 5.0.1 (Redis client library)
- Werkzeug 3.0.1 (WSGI utilities)

[View requirements.txt](https://github.com/aljimenez28/flask-redis-docker/blob/main/requirements.txt)

## Installation and Deployment

### 1. Clone the Repository
```bash
git clone https://github.com/aljimenez28/flask-redis-docker.git
cd flask-redis-docker
```

### 2. Build the Application
```bash
docker-compose build
```

This command:
- Pulls the Redis 7 Alpine image
- Builds the custom Flask image from the Dockerfile
- Installs Python dependencies

**Expected output:**
```
Building web
Step 1/8 : FROM python:3.11-slim
Step 2/8 : WORKDIR /app
...
Successfully built [image_id]
Successfully tagged flask-redis-docker_web:latest
```

### 3. Start the Application
```bash
docker-compose up -d
```

The `-d` flag runs containers in detached mode (background).

**Expected output:**
```
Creating network "flask-redis-docker_app-network" with driver "bridge"
Creating volume "flask-redis-docker_redis_data" with local driver
Creating redis-cache ... done
Creating flask-app   ... done
```

### 4. Verify Running Containers
```bash
docker ps
```

You should see two containers:
- `flask-app` (port 8080:5000)
- `redis-cache` (port 6379:6379)

### 5. Access the Application
Open your web browser and navigate to:
```
http://10.0.5.12:8080
```
or
```
http://localhost:8080
```

You should see the Flask application with a visitor counter that increments on each page refresh.

## Container Management

### View Logs
```bash
# All services
docker-compose logs

# Flask application only
docker-compose logs web

# Redis only
docker-compose logs redis

# Follow logs in real-time
docker-compose logs -f
```

### Stop the Application
```bash
docker-compose down
```

### Stop and Remove All Data
```bash
docker-compose down -v
```

**Warning:** This removes the Redis volume and all stored data.

### Restart the Application
```bash
docker-compose restart
```

### Rebuild After Code Changes
```bash
docker-compose up -d --build
```

## Application Features

### Visitor Counter
- Automatically increments on each page visit
- Stored in Redis cache
- Persists across container restarts
- Can be reset via `/reset` endpoint

### Redis Integration
- Key-value storage for visit count
- Message caching demonstration
- Fast in-memory operations
- Data persistence with AOF (Append-Only File)

## Network Configuration
- **Network Name:** app-network
- **Network Type:** Bridge
- **Flask Port:** 8080 (host) → 5000 (container)
- **Redis Port:** 6379 (exposed for debugging, not required for app)

Containers reference each other by service name:
- Flask connects to Redis using hostname `redis`
- Docker's internal DNS resolves service names to container IPs

## Volume Management
Persistent data storage:
- **redis_data:** Stores Redis database files (AOF)
- Survives container stops and restarts
- Only removed with `docker-compose down -v`

## Environment Variables
Configured in docker-compose.yml:

**Flask Service:**
- `REDIS_HOST`: redis (service name)
- `REDIS_PORT`: 6379
- `FLASK_ENV`: production

## Testing Redis Connection

### Access Redis CLI
```bash
docker exec -it redis-cache redis-cli
```

### Check Visitor Count
```
127.0.0.1:6379> GET visits
"42"
```

### View All Keys
```
127.0.0.1:6379> KEYS *
1) "visits"
2) "message"
```

### Exit Redis CLI
```
127.0.0.1:6379> exit
```

## Troubleshooting

### Issue: Flask shows "Connection refused" to Redis
**Cause:** Redis container not ready or network misconfiguration

**Solution:**
```bash
# Check Redis health
docker exec redis-cache redis-cli ping
# Should return: PONG

# Check logs
docker-compose logs redis
```

### Issue: Port 8080 already in use
**Cause:** Another service using port 8080

**Solution:** Edit docker-compose.yml:
```yaml
ports:
  - "8081:5000"  # Change 8080 to any available port
```

### Issue: "ModuleNotFoundError" in Flask container
**Cause:** Dependencies not installed

**Solution:**
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Issue: Visitor count resets to 0
**Cause:** Redis volume was removed

**Solution:** This is expected if you ran `docker-compose down -v`. Data persists only if you use `docker-compose down` (without `-v`).

## Security Considerations
- Redis is exposed on port 6379 for demonstration only
- In production:
  - Don't expose Redis port externally
  - Use Redis password authentication
  - Implement proper firewall rules
  - Use environment files (`.env`) for sensitive data
  - Enable SSL/TLS for Redis connections
  - Regular security updates for base images

## Development Workflow

### Make Code Changes
1. Edit `app.py` locally
2. Changes are automatically reflected (volume mount)
3. Refresh browser to see updates

### Add Python Dependencies
1. Add package to `requirements.txt`
2. Rebuild: `docker-compose up -d --build`

## Project Structure
```
flask-redis-docker/
├── app.py                  # Flask application code
├── requirements.txt        # Python dependencies
├── Dockerfile             # Custom Flask image definition
├── docker-compose.yml     # Container orchestration
├── README.md             # This file
└── .gitignore            # Git ignore rules
```

## Technology Stack
- **Flask 3.0:** Modern Python web framework
- **Redis 7:** High-performance in-memory data store
- **Python 3.11:** Application runtime
- **Docker:** Container platform
- **Docker Compose:** Multi-container orchestration
- **Alpine Linux:** Lightweight Redis base image

## Use Cases Demonstrated
- Web application containerization
- Caching and session management
- Inter-container networking
- Data persistence in containers
- Health check implementation
- Dependency management between services

## Performance
- **Redis Response Time:** <1ms for cached operations
- **Flask Response Time:** ~10-50ms depending on load
- **Container Startup:** ~5 seconds total
- **Memory Usage:** ~100MB combined (Flask + Redis)

## Future Enhancements
- Add user authentication
- Implement session management
- Add more Redis data structures (lists, sets, sorted sets)
- Create RESTful API endpoints
- Add Nginx reverse proxy
- Implement rate limiting
- Add monitoring with Prometheus

## References
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Redis Documentation](https://redis.io/documentation)
- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Python Redis Client](https://redis-py.readthedocs.io/)

## Author
Built as part of SYS265 Docker Project by Alejandra Jimenez

## License
This project is for educational purposes.

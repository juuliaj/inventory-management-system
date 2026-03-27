#!/bin/bash
# Docker Management Script

echo "🐳 Docker Management for IMS"
echo ""
echo "Choose an option:"
echo "1. Stop container"
echo "2. Start with live code updates (recommended)"
echo "3. Rebuild and restart"
echo "4. View running containers"
echo ""

# Stop container function
stop_container() {
    echo "Stopping container..."
    docker stop ims-container 2>/dev/null
    docker rm ims-container 2>/dev/null
    echo "✅ Container stopped and removed"
}

# Start with volume (live updates)
start_with_volumes() {
    stop_container
    echo "Starting container with live code updates..."
    docker run -d --name ims-container \
        -p 6081:6080 \
        -v "$(pwd):/app" \
        ims-app
    echo "✅ Container started with live updates"
    echo "Access: docker exec -it ims-container bash"
}

# Rebuild
rebuild() {
    stop_container
    echo "Rebuilding image..."
    docker build -t ims-app .
    echo "Starting container..."
    docker run -d --name ims-container -p 6081:6080 ims-app
    echo "✅ Rebuilt and started"
}

# Show usage
if [ -z "$1" ]; then
    echo "Usage:"
    echo "  ./docker_manage.sh stop      - Stop container"
    echo "  ./docker_manage.sh live      - Start with live updates"
    echo "  ./docker_manage.sh rebuild   - Rebuild and restart"
    echo "  ./docker_manage.sh ps        - Show running containers"
else
    case "$1" in
        stop)
            stop_container
            ;;
        live)
            start_with_volumes
            ;;
        rebuild)
            rebuild
            ;;
        ps)
            docker ps | grep ims
            ;;
        *)
            echo "Unknown option: $1"
            ;;
    esac
fi


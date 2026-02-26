#!/bin/zsh

# ---- Build the image ----
echo "🔨 Building Docker image..."
docker build -t ims-app "$(dirname "$0")"

# ---- Stop any existing container using port 6080 ----
EXISTING=$(docker ps -q --filter "publish=6080")
if [[ -n "$EXISTING" ]]; then
    echo "⛔ Stopping existing container on port 6080..."
    docker stop $EXISTING
fi

# ---- Run the container ----
echo "▶️  Starting IMS container..."
echo "🌐 Open http://localhost:6080/vnc.html?resize=scale in your browser once the container starts"
docker run --rm -p 6080:6080 ims-app

EXIT_CODE=$?
if [[ $EXIT_CODE -ne 0 ]]; then
    echo "❌ Container exited with error code $EXIT_CODE"
else
    echo "✅ App closed cleanly."
fi


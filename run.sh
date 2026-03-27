#!/bin/zsh

# ---- Resolve project directory (works whether you run from anywhere) ----
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
DB_FILE="$SCRIPT_DIR/ims.db"

# ---- Build the image ----
echo "🔨 Building Docker image..."
docker build -t ims-app "$SCRIPT_DIR"

# ---- Stop any existing container using port 6080 ----
EXISTING=$(docker ps -q --filter "publish=6080")
if [[ -n "$EXISTING" ]]; then
    echo "⛔ Stopping existing container on port 6080..."
    docker stop $EXISTING
fi

# ---- Ensure the database file exists on the host before mounting ----
# Without this, Docker creates a directory at that path instead of a file.
if [[ ! -f "$DB_FILE" ]]; then
    echo "📦 No existing database found — creating empty ims.db on host..."
    touch "$DB_FILE"
fi

# ---- Run the container ----
# The database is bind-mounted from the host so it persists across runs.
# All Python files are also mounted so code changes take effect immediately.
echo "▶️  Starting IMS container..."
echo "🌐 Open http://localhost:6080/vnc.html?resize=scale in your browser once the container starts"
docker run --rm -p 6080:6080 \
    -v "$DB_FILE:/app/ims.db" \
    -v "$SCRIPT_DIR/dashboard.py:/app/dashboard.py" \
    -v "$SCRIPT_DIR/employee.py:/app/employee.py" \
    -v "$SCRIPT_DIR/supplier.py:/app/supplier.py" \
    -v "$SCRIPT_DIR/category.py:/app/category.py" \
    -v "$SCRIPT_DIR/product.py:/app/product.py" \
    -v "$SCRIPT_DIR/billing.py:/app/billing.py" \
    -v "$SCRIPT_DIR/sales.py:/app/sales.py" \
    ims-app

EXIT_CODE=$?
if [[ $EXIT_CODE -ne 0 ]]; then
    echo "❌ Container exited with error code $EXIT_CODE"
else
    echo "✅ App closed cleanly."
fi


#!/bin/bash
set -e

# Start virtual framebuffer display
Xvfb :99 -screen 0 1400x750x24 &
sleep 1

export DISPLAY=:99

# Start VNC server (no password, allow multiple connections)
x11vnc -display :99 -nopw -forever -shared -quiet &
sleep 1

# Start noVNC websocket proxy so the app is viewable in a browser
websockify --web /usr/share/novnc/ 6080 localhost:5900 &
sleep 1

echo "🌐 Open http://localhost:6080/vnc.html?resize=scale in your browser to view the app"

# Run the app
python3 /app/dashboard.py


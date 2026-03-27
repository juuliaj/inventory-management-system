# Use Ubuntu 22.04 which supports python3-tk natively
FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

# Install Python, Tkinter, virtual display, VNC, and noVNC
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-tk \
    libjpeg-dev \
    libtiff-dev \
    libpng-dev \
    xvfb \
    x11vnc \
    novnc \
    websockify \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy project files into container
COPY . /app

# Install Python dependencies from requirements.txt
RUN pip3 install --upgrade pip && pip3 install -r requirements.txt

COPY start.sh /start.sh
RUN chmod +x /start.sh

EXPOSE 6080

# Keep container running so you can access it
CMD ["tail", "-f", "/dev/null"]

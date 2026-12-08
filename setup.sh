
#!/bin/bash

set -e

echo "Setting up Raspberry Pi DHT11 + Firebase project..."

sudo apt update

sudo apt install -y \
    python3-venv \
    python3-dev \
    libgpiod-dev

echo "Creating virtual environment..."

python3 -m venv .venv

echo "Installing Python dependencies..."

.venv/bin/python -m pip install --upgrade pip

.venv/bin/python -m pip install -r requirements.txt

.venv/bin/python -m pip install \
    adafruit-blinka \
    adafruit-circuitpython-dht \
    "gpiod>=2.2.2,<3"

echo ""
echo "Setup completed successfully!"
echo ""
echo "Run the project using:"
echo "python3 main.py"

#!/bin/bash

echo "=== Starting Line Crossing Counter Dashboard ==="
echo ""

if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Running installation..."
    ./install.sh
    if [ $? -ne 0 ]; then
        exit 1
    fi
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Starting Flask server..."
echo "Dashboard will be available at: http://localhost:5001"
echo "Press Ctrl+C to stop"
echo ""

export PORT=5001
python app.py


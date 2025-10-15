#!/bin/bash

echo "=== Line Crossing Counter Dashboard ==="
echo ""

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing/Updating dependencies..."
pip install -r requirements.txt

echo ""
echo "Starting Flask server..."
echo "Dashboard will be available at: http://localhost:5001"
echo ""

export PORT=5001
python app.py


#!/bin/bash

echo "=== Installing Line Crossing Counter ==="
echo ""

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "Error: Failed to create virtual environment"
        echo "Make sure Python 3.8+ is installed"
        exit 1
    fi
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Installing dependencies (this may take a few minutes)..."
pip install --upgrade pip
pip install flask opencv-python ultralytics pandas numpy tqdm supervision werkzeug

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Installation complete!"
    echo ""
    echo "To start the application, run:"
    echo "  source venv/bin/activate"
    echo "  python app.py"
    echo ""
    echo "Or simply run: ./run.sh"
else
    echo ""
    echo "✗ Installation failed"
    echo "Try installing with specific versions:"
    echo "  pip install -r requirements.txt"
    exit 1
fi





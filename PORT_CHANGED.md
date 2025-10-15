# Port Changed to 5001

## Issue Resolved ✅

Port 5000 was in use by macOS AirPlay Receiver. The app now uses **port 5001** by default.

## Access the Dashboard

Open your browser to:
```
http://localhost:5001
```

## Running the App

Simply run:
```bash
./run.sh
```

Or manually:
```bash
source venv/bin/activate
export PORT=5001
python app.py
```

## Custom Port

To use a different port:
```bash
export PORT=8080
python app.py
```

Then access at `http://localhost:8080`

## Alternative: Disable AirPlay Receiver (macOS)

If you prefer to use port 5000:

1. Open **System Settings**
2. Go to **General** → **AirDrop & Handoff**
3. Turn off **AirPlay Receiver**
4. Change port back to 5000 in app.py

## Current Status

✅ Installation complete
✅ All dependencies installed
✅ Port changed to 5001
✅ App is ready to use

**Open http://localhost:5001 now!**





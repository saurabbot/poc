# Quick Start Guide

## Installation

### Option 1: Automatic (Recommended)
```bash
./install.sh
```

This will:
- Create a virtual environment
- Install all dependencies
- Verify installation

Then run:
```bash
./run.sh
```

### Option 2: Manual installation
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install flask opencv-python ultralytics pandas numpy tqdm supervision werkzeug
python app.py
```

**Important:** Python 3.8+ required. Works with Python 3.13.

## Using the Dashboard

1. **Open your browser** and go to `http://localhost:5000`

2. **Upload a video**:
   - Drag and drop a video file, or click to browse
   - Supported formats: MP4, AVI, MOV, MKV

3. **Select counting line**:
   - Click **point 1** on the video frame
   - Click **point 2** to complete the line
   - The blue arrow shows the ENTRY direction
   - Click "Reset Points" if you want to start over

4. **Start processing**:
   - Click "Start Processing" button
   - Wait for the progress bar to complete

5. **View results**:
   - See entry/exit counts
   - Watch the annotated video
   - Download the processed video

## Understanding the Results

- **Green boxes**: Objects that entered (crossed the line in the arrow direction)
- **Red boxes**: Objects that exited (crossed against the arrow direction)
- **Yellow boxes**: Tracked objects that haven't crossed yet
- **Colored trails**: Movement history of each tracked object

## Tips

- Draw the counting line perpendicular to the expected flow for best accuracy
- The arrow direction (point 1 → point 2) defines ENTRY
- Processing time depends on video length and resolution
- First run will download the YOLO model (~130MB)

## Troubleshooting

**Port already in use:**
```bash
lsof -ti:5000 | xargs kill -9
```

**Dependencies installation fails:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Out of memory:**
- Try with a shorter/smaller video
- Close other applications
- Consider using yolov8n.pt instead of yolov8x.pt in detector.py

## File Structure After Running

```
poc-1/
├── uploads/        # Temporary uploaded videos (auto-created)
├── outputs/        # Processed videos (auto-created)
├── yolov8x.pt     # YOLO model (auto-downloaded)
└── ...
```

## Next Steps

- Customize detection parameters in `detector.py`
- Modify the UI styling in `static/style.css`
- Add authentication for production use
- Enable GPU acceleration for faster processing


# Line Crossing Counter Dashboard

A web-based dashboard for counting pedestrians crossing a virtual line in video footage using YOLOv8 object detection and tracking.

## Features

- **Web Interface**: Upload videos through a modern, intuitive dashboard
- **Interactive Line Selection**: Click two points on the video frame to define your counting line
- **Real-time Processing**: Track processing progress with a visual progress bar
- **Directional Counting**: Separate counts for entries and exits
- **Video Output**: Download the annotated video with tracking visualizations
- **Results Dashboard**: View comprehensive statistics including entries, exits, and net count

## Requirements

- Python 3.8+
- YOLO model weights (yolov8x.pt)

## Installation

1. Clone or download this repository

2. Run the installation script:
```bash
./install.sh
```

Or install manually:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. The YOLOv8 model will be automatically downloaded on first run

**Note:** Requires Python 3.8 or higher. Tested with Python 3.13.

## Usage

### Quick Start
```bash
./run.sh
```

### Manual Start
```bash
source venv/bin/activate
python app.py
```

Then open your browser and navigate to:
```
http://localhost:5000
```

3. Follow the workflow:
   - **Upload**: Drag and drop or select a video file (MP4, AVI, MOV, MKV)
   - **Select Line**: Click two points on the displayed frame to create your counting line
     - Point 1 → Point 2 defines the ENTRY direction (shown with blue arrow)
     - Crossing from left to right of the arrow = ENTRY
     - Crossing from right to left of the arrow = EXIT
   - **Process**: Click "Start Processing" and wait for completion
   - **Results**: View statistics and download the annotated video

## How It Works

1. **Object Detection**: Uses YOLOv8 to detect pedestrians in each frame
2. **Tracking**: Assigns unique IDs to detected persons and tracks their movement
3. **Line Crossing Detection**: Monitors when tracked objects cross the virtual line
4. **Direction Determination**: Calculates crossing direction based on trajectory
5. **Visualization**: Annotates the video with:
   - Green boxes for entries
   - Red boxes for exits
   - Yellow boxes for tracked objects
   - Tracking trails
   - Real-time counters

## Project Structure

```
poc-1/
├── app.py              # Flask web application
├── detector.py         # Core detection and tracking logic
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html     # Dashboard HTML
├── static/
│   ├── style.css      # Dashboard styling
│   └── script.js      # Frontend logic
├── uploads/           # Temporary uploaded videos
└── outputs/           # Processed output videos
```

## Technical Details

- **Detection Model**: YOLOv8x (person class only)
- **Tracking Algorithm**: Custom centroid-based tracking with temporal filtering
- **Line Crossing Algorithm**: Cross-product based side-of-line calculation
- **Frontend**: Vanilla JavaScript with HTML5 Canvas
- **Backend**: Flask with async processing
- **Video Processing**: OpenCV

## Configuration

Key parameters in `detector.py`:
- `conf_level`: Detection confidence threshold (default: 0.25)
- `thr_centers`: Distance threshold for tracking (default: 30 pixels)
- `frame_max`: Maximum frame gap for tracking (default: 10 frames)
- `patience`: Track history length (default: 100 frames)

## Troubleshooting

**Video upload fails:**
- Check file format (MP4, AVI, MOV, MKV supported)
- Ensure file size is under 500MB
- Verify video codec compatibility

**Processing errors:**
- Ensure YOLO model is downloaded
- Check available disk space for outputs
- Verify Python dependencies are installed

**Slow processing:**
- Use smaller resolution videos
- Consider using a lighter YOLO model (yolov8n.pt instead of yolov8x.pt)
- Enable GPU acceleration if available

## License

This project uses the YOLO model from Ultralytics. Please refer to their license terms.

## Credits

Built with:
- YOLOv8 by Ultralytics
- OpenCV
- Flask
- Supervision


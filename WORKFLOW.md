# Application Workflow

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        User Browser                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Upload Video │→ │ Select Line  │→ │View Results  │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└────────────┬────────────────┬────────────────┬──────────────┘
             │                │                │
             ▼                ▼                ▼
┌─────────────────────────────────────────────────────────────┐
│                      Flask Backend                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │/upload       │  │/process      │  │/status       │      │
│  │- Save video  │  │- Start job   │  │- Check prog. │      │
│  │- Get frame   │  │- Background  │  │- Get results │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                    Detection Engine                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ detector.py                                          │   │
│  │                                                      │   │
│  │  1. Load video frame by frame                       │   │
│  │  2. YOLOv8 person detection                         │   │
│  │  3. Track objects (centroid-based)                  │   │
│  │  4. Check line crossing                             │   │
│  │  5. Determine direction (entry/exit)                │   │
│  │  6. Annotate frame                                  │   │
│  │  7. Write to output video                           │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Detailed Processing Flow

### 1. Video Upload
```
User Action          Frontend                Backend
    │                    │                      │
    ├──Select File──────►│                      │
    │                    ├──FormData POST──────►│
    │                    │                      ├─Save to uploads/
    │                    │                      ├─Extract 1st frame
    │                    │                      ├─Encode as Base64
    │                    │◄─────JSON Response───┤
    │                    │  (job_id, frame)     │
    │◄─Show Frame────────┤                      │
```

### 2. Line Selection
```
User Action          Canvas                   State
    │                    │                      │
    ├──Click Point 1────►│                      │
    │                    ├──Draw Green Circle──►│
    │                    │                      ├─Store (x1, y1)
    ├──Click Point 2────►│                      │
    │                    ├──Draw Green Circle──►│
    │                    │                      ├─Store (x2, y2)
    │                    ├──Draw Red Line──────►│
    │                    ├──Draw Blue Arrow────►│
    │◄─Enable Button─────┤                      │
```

### 3. Processing
```
User Action          Frontend                Backend                  Detector
    │                    │                      │                          │
    ├──Start Processing─►│                      │                          │
    │                    ├──POST /process──────►│                          │
    │                    │  {job_id, points}    ├─Create background job──►│
    │                    │                      │                          ├─Init YOLO
    │                    │                      │                          ├─Loop frames:
    │                    │                      │                          │  ├─Detect
    │                    ├──Poll /status───────►│                          │  ├─Track
    │                    │                      ├──Return progress─────────┤  ├─Check line
    │◄─Update Progress───┤                      │                          │  ├─Annotate
    │    Bar             │                      │                          │  └─Write
    │                    │                      │                          │
    │                    ├──Poll /status───────►│                          │
    │                    │                      ├──Return completed────────┤
    │◄─Show Results──────┤  {entries, exits}    │                          │
```

### 4. Results Display
```
Frontend                      Backend
    │                            │
    ├──Request /video/{job_id}──►│
    │                            ├─Stream video file
    │◄─────Video Stream──────────┤
    │                            │
    ├──Click Download───────────►│
    │                            ├─Send as attachment
    │◄─────Download File─────────┤
```

## Detection Algorithm

### Tracking Logic
```
For each frame:
  ├─ Detect persons with YOLO
  │
  └─ For each detection:
      ├─ Calculate center point (cx, cy)
      │
      ├─ Match with existing tracks:
      │   ├─ Find nearest center within threshold
      │   ├─ If found: Update existing track
      │   └─ If not found: Create new track ID
      │
      └─ Add to tracking history
```

### Line Crossing Detection
```
For each tracked object:
  ├─ Get last 2 positions
  │
  ├─ Calculate side of line for each position:
  │   side = (x2-x1)*(py-y1) - (y2-y1)*(px-x1)
  │
  ├─ Check if signs are different (crossed):
  │   if prev_side * curr_side < 0:
  │     ├─ Mark as crossed
  │     └─ Determine direction:
  │         ├─ prev_side > 0 → ENTRY
  │         └─ prev_side < 0 → EXIT
  │
  └─ Update counters
```

## File Organization

```
poc-1/
├── Frontend
│   ├── templates/index.html      # Main UI structure
│   └── static/
│       ├── style.css             # Modern responsive styling
│       └── script.js             # Canvas interaction & AJAX
│
├── Backend
│   ├── app.py                    # Flask routes & session handling
│   ├── detector.py               # Core detection logic
│   ├── config.py                 # Configuration settings
│   └── wsgi.py                   # Production entry point
│
├── Data Storage
│   ├── uploads/                  # Temporary video storage
│   └── outputs/                  # Processed video storage
│
└── Documentation
    ├── README.md                 # Full documentation
    ├── QUICKSTART.md             # Quick start guide
    └── WORKFLOW.md               # This file
```

## State Management

### Session Data (Flask)
```python
session[job_id] = {
    'video_path': '/path/to/upload.mp4',
    'status': 'uploaded'
}
```

### Processing Status (In-Memory)
```python
processing_status[job_id] = {
    'status': 'processing',      # or 'completed', 'error'
    'progress': 42,              # current frame
    'total': 1000,               # total frames
    'results': {                 # when completed
        'entries': 15,
        'exits': 8,
        'net': 7
    },
    'output_path': '/path/to/output.mp4'
}
```

### Frontend State (JavaScript)
```javascript
{
    jobId: 'uuid-string',
    selectedPoints: [{x, y}, {x, y}],
    frameImage: 'base64-encoded-image',
    frameWidth: 1920,
    frameHeight: 1080,
    canvasScale: 0.7
}
```

## Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | HTML5 Canvas | Interactive point selection |
| Frontend | Vanilla JavaScript | Client-side logic |
| Frontend | CSS3 | Modern responsive UI |
| Backend | Flask | Web framework |
| Backend | Threading | Async video processing |
| Detection | YOLOv8 | Object detection |
| Detection | OpenCV | Video processing |
| Detection | NumPy | Numerical operations |
| Tracking | Custom Algorithm | Centroid-based tracking |





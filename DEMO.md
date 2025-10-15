# Demo Guide

## Visual Walkthrough

### Step 1: Start the Application
```bash
./start.sh
```

You should see:
```
=== Line Crossing Counter Dashboard ===

Creating virtual environment...
Activating virtual environment...
Installing/Updating dependencies...
...
Starting Flask server...
Dashboard will be available at: http://localhost:5000

 * Running on http://0.0.0.0:5000
```

### Step 2: Access the Dashboard

Open your browser to `http://localhost:5000`

You'll see:
```
┌────────────────────────────────────────────┐
│   🎥 Line Crossing Counter                 │
│   Upload a video, select counting line,    │
│   and analyze pedestrian traffic           │
├────────────────────────────────────────────┤
│                                            │
│        ┌─────────────────────┐            │
│        │     Upload Icon     │            │
│        │         ⬆️           │            │
│        │                     │            │
│        │  Drop video file    │            │
│        │  here or click to   │            │
│        │      browse         │            │
│        │                     │            │
│        │  Supported formats: │            │
│        │  MP4, AVI, MOV, MKV │            │
│        └─────────────────────┘            │
│                                            │
└────────────────────────────────────────────┘
```

### Step 3: Upload Video

Drag and drop or click to select a video file.

After upload:
```
┌────────────────────────────────────────────┐
│   Select Counting Line                     │
├────────────────────────────────────────────┤
│                                            │
│  ① Click on the video frame to set the    │
│     first point of the counting line      │
│                                            │
│  ② Click to set the second point          │
│                                            │
│  ③ The blue arrow shows ENTRY direction   │
│                                            │
├────────────────────────────────────────────┤
│  ┌──────────────────────────────────────┐ │
│  │                                      │ │
│  │        [Video First Frame]           │ │
│  │                                      │ │
│  │         Click here to mark           │ │
│  │         counting line points         │ │
│  │                                      │ │
│  └──────────────────────────────────────┘ │
│                                            │
│  [Reset Points]    [Start Processing]     │
│                                            │
└────────────────────────────────────────────┘
```

### Step 4: Mark Points

Click two points on the frame:

```
Point 1 clicked:
┌──────────────────────────────────────┐
│                                      │
│            ●① (green circle)         │
│                                      │
│                                      │
└──────────────────────────────────────┘

Points 1 & 2 clicked:
┌──────────────────────────────────────┐
│                                      │
│            ●①────────────●②          │
│           (red line)                 │
│            └──────────────→          │
│           (blue arrow = ENTRY)       │
│                                      │
└──────────────────────────────────────┘
```

### Step 5: Processing

Click "Start Processing":

```
┌────────────────────────────────────────────┐
│   Processing Video...                      │
├────────────────────────────────────────────┤
│                                            │
│  ┌────────────────────────────────────┐   │
│  │████████████░░░░░░░░░░░░░░░░░░░░░░│   │
│  └────────────────────────────────────┘   │
│                                            │
│              42%                           │
│                                            │
│              ⌛ Loading...                 │
│                                            │
└────────────────────────────────────────────┘
```

### Step 6: View Results

Processing complete:

```
┌────────────────────────────────────────────┐
│   Results                                  │
├────────────────────────────────────────────┤
│                                            │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐ │
│  │    ↓     │  │    ↑     │  │    ⇅     │ │
│  │ Entries  │  │  Exits   │  │Net Count │ │
│  │    15    │  │    8     │  │    7     │ │
│  └──────────┘  └──────────┘  └──────────┘ │
│   (Green)       (Red)         (Blue)       │
│                                            │
│   Annotated Video                          │
│  ┌────────────────────────────────────┐   │
│  │ ▶️                                  │   │
│  │  [Video Player with tracking]      │   │
│  │                                    │   │
│  │  ENTRIES: 15                       │   │
│  │  EXITS: 8                          │   │
│  │  NET: 7                            │   │
│  │                                    │   │
│  └────────────────────────────────────┘   │
│                                            │
│  [Download Video]  [Process Another]      │
│                                            │
└────────────────────────────────────────────┘
```

## Example Video Annotations

The processed video will show:

```
┌─────────────────────────────────────────┐
│ ENTRIES: 15                             │
│ EXITS: 8              ┌─────────┐       │
│ NET: 7                │ ID3:0.95│       │
│                       │  ●●●●●  │       │
│                       │  ●●●    │       │
│      ────────────────────────────────→  │
│     (counting line with arrow)          │
│                                         │
│        ┌─────────┐                      │
│        │ ID5:0.87│                      │
│        │  ●●●●   │                      │
│        │  ●●●    │                      │
│        └─────────┘                      │
│                                         │
└─────────────────────────────────────────┘

Legend:
- Green boxes = Entry detected
- Red boxes = Exit detected
- Yellow boxes = Tracking (not crossed)
- Colored dots = Movement trail
```

## Test with Sample Scenarios

### Scenario 1: Store Entrance
- Draw line across the doorway
- Arrow pointing inward = entries
- People entering = green boxes
- People exiting = red boxes

### Scenario 2: Hallway Traffic
- Draw line perpendicular to hallway
- Arrow showing "positive" direction
- Bidirectional counting

### Scenario 3: Queue Monitoring
- Draw line at queue start
- Count people joining vs leaving

## Performance Expectations

| Video Length | Resolution | Processing Time* |
|-------------|-----------|-----------------|
| 30 seconds  | 720p      | ~2-3 minutes   |
| 1 minute    | 1080p     | ~5-7 minutes   |
| 5 minutes   | 1080p     | ~25-35 minutes |

*Times vary based on:
- CPU speed
- Number of people in frame
- Video frame rate
- GPU availability

## Tips for Best Results

1. **Camera Position**
   - Use overhead angle when possible
   - Avoid extreme angles
   - Minimize occlusion

2. **Line Placement**
   - Perpendicular to movement
   - Clear separation between sides
   - Avoid high-traffic crossing points

3. **Video Quality**
   - Good lighting
   - Stable camera
   - Clear view of people

4. **Performance**
   - Start with short clips (30s-1min)
   - Test line position before full video
   - Use lower resolution for faster processing

## Troubleshooting Demo Issues

**No detections:**
- Check if people are clearly visible
- Adjust DETECTION_CONFIDENCE in config.py
- Ensure YOLO model downloaded

**Wrong counts:**
- Verify line placement
- Check arrow direction
- Adjust TRACKING_THRESHOLD

**Slow processing:**
- Use smaller video
- Change to yolov8n.pt (faster but less accurate)
- Close other applications

**Video won't upload:**
- Check file size (max 500MB)
- Verify format (MP4, AVI, MOV, MKV)
- Check browser console for errors





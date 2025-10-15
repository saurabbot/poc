# Installation Help

## Python 3.13 Compatibility Issue Fixed

The original `requirements.txt` had pandas 2.1.3 which is not compatible with Python 3.13. This has been fixed.

## Installation Methods

### Method 1: Automated Install (Recommended)
```bash
./install.sh
./run.sh
```

### Method 2: Manual Install
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

If you get errors, try installing without version pinning:
```bash
pip install flask opencv-python ultralytics pandas numpy tqdm supervision werkzeug
```

### Method 3: Install with Conda (Alternative)
```bash
conda create -n linecrossing python=3.11
conda activate linecrossing
pip install -r requirements.txt
python app.py
```

## Common Issues

### Issue: pandas build fails on Python 3.13
**Solution:** Use the updated requirements.txt which uses `pandas>=2.2.0`

### Issue: No module named 'flask'
**Solution:** Activate the virtual environment first:
```bash
source venv/bin/activate
python app.py
```

### Issue: Command not found: ./install.sh
**Solution:** Make the script executable:
```bash
chmod +x install.sh run.sh
./install.sh
```

### Issue: OpenCV import error
**Solution:** Install system dependencies (macOS):
```bash
brew install opencv
```

Or use headless version:
```bash
pip uninstall opencv-python
pip install opencv-python-headless
```

### Issue: YOLO model download fails
**Solution:** Download manually:
```bash
wget https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8x.pt
```

## Verify Installation

Run the test script:
```bash
python test_setup.py
```

This will check:
- All required packages
- Directory structure
- Required files

## System Requirements

| Requirement | Minimum | Recommended |
|------------|---------|-------------|
| Python | 3.8 | 3.11+ |
| RAM | 4 GB | 8 GB+ |
| Disk Space | 2 GB | 5 GB+ |
| CPU | 2 cores | 4+ cores |

## Platform-Specific Notes

### macOS
- Use Homebrew Python: `brew install python@3.11`
- May need Xcode Command Line Tools: `xcode-select --install`

### Linux
- Install system packages: `sudo apt-get install python3-dev python3-pip`
- For OpenCV: `sudo apt-get install libopencv-dev`

### Windows
- Use Python from python.org
- Visual C++ redistributable may be required
- Consider using WSL2 for better compatibility

## Next Steps

Once installed successfully:
1. Run `./run.sh` or `python app.py`
2. Open `http://localhost:5000`
3. Upload a test video
4. Follow the on-screen instructions





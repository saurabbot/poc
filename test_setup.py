#!/usr/bin/env python3

import sys
import importlib

def test_imports():
    print("Testing required packages...")
    packages = [
        ('flask', 'Flask'),
        ('cv2', 'OpenCV'),
        ('ultralytics', 'YOLO'),
        ('pandas', 'Pandas'),
        ('numpy', 'NumPy'),
        ('tqdm', 'tqdm'),
        ('supervision', 'Supervision'),
        ('werkzeug', 'Werkzeug')
    ]
    
    all_ok = True
    for package, name in packages:
        try:
            importlib.import_module(package)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} - NOT INSTALLED")
            all_ok = False
    
    return all_ok

def test_directories():
    import os
    print("\nChecking directories...")
    dirs = ['uploads', 'outputs', 'templates', 'static']
    all_ok = True
    
    for d in dirs:
        if os.path.exists(d):
            print(f"✓ {d}/")
        else:
            print(f"✗ {d}/ - MISSING")
            all_ok = False
    
    return all_ok

def test_files():
    import os
    print("\nChecking required files...")
    files = [
        'app.py',
        'detector.py',
        'requirements.txt',
        'templates/index.html',
        'static/script.js',
        'static/style.css'
    ]
    all_ok = True
    
    for f in files:
        if os.path.exists(f):
            print(f"✓ {f}")
        else:
            print(f"✗ {f} - MISSING")
            all_ok = False
    
    return all_ok

def main():
    print("=" * 50)
    print("Line Crossing Counter - Setup Test")
    print("=" * 50)
    print()
    
    imports_ok = test_imports()
    dirs_ok = test_directories()
    files_ok = test_files()
    
    print("\n" + "=" * 50)
    if imports_ok and dirs_ok and files_ok:
        print("✓ All checks passed! Ready to run.")
        print("\nRun the application with:")
        print("  python app.py")
        print("\nor use the start script:")
        print("  ./start.sh")
        return 0
    else:
        print("✗ Some checks failed.")
        if not imports_ok:
            print("\nInstall missing packages:")
            print("  pip install -r requirements.txt")
        return 1

if __name__ == "__main__":
    sys.exit(main())





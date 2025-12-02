Face Capture (YOLO) — README

This project contains `face_capture_yolo.py`, a small Python program to capture camera frames and detect faces.

Features
- If you provide YOLO face weights, the script will use Ultralytics YOLO for detection (better accuracy).
- If YOLO weights are not provided or fail to load, the script falls back to OpenCV Haar Cascade detector.

Requirements
- Python 3.8+
- Install dependencies:

```powershell
pip install opencv-python numpy
# If you want to use YOLO (recommended):
pip install ultralytics
```

How to run
1. Start the script with Haar fallback (no extra files required):

```powershell
python face_capture_yolo.py
```

2. Use YOLO weights (if you have a YOLO face model):

```powershell
python face_capture_yolo.py --weights C:\path\to\yolov8-face.pt
```

Notes on YOLO face weights
- This script does not bundle any YOLO face weights. You need a YOLO-format face detection weights file (e.g. `yolov8n-face.pt`).
- Where to get weights:
  - You can train your own YOLO model for face detection, or
  - Search public repos that provide pretrained YOLO face models (e.g. `yolov5-face`, `yolov8-face`).
- After obtaining the weights file, pass its path with `--weights`.

Controls
- Press `q` or `Esc` to quit
- Press `c` to capture the current frame (saved as `capture_<timestamp>.jpg`)

If you want, I can help:
- Download a known YOLO face weights into your project and configure the script to use it, or
- Modify the script to try to auto-download a specific public model (I prefer local copy for reliability).

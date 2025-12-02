"""
app.py - Flask backend for YOLO face detection

Provides REST API endpoints:
  GET  /                           - serves static files (index.html, etc)
  POST /api/detect                 - accepts base64 frame, returns face detections as JSON

Usage:
  pip install flask flask-cors opencv-python numpy ultralytics
  python app.py
  # Server will run at http://localhost:5000

"""

import os
import base64
import io
import json
import time
from threading import Lock

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import cv2
import numpy as np

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

# Global detector (lazy-loaded)
detector = None
detector_lock = Lock()

# Config
YOLO_WEIGHTS = None  # If set, use YOLO; otherwise use Haar cascade
USE_HAAR_CASCADE = True


class YOLOFaceDetector:
    def __init__(self, weights_path):
        try:
            from ultralytics import YOLO
        except ImportError:
            raise RuntimeError('Ultralytics not installed. Run: pip install ultralytics')
        if not os.path.exists(weights_path):
            raise FileNotFoundError(f'YOLO weights not found: {weights_path}')
        self.model = YOLO(weights_path)
        print(f'[YOLO] Loaded weights: {weights_path}')

    def detect(self, frame):
        """Returns list of dicts: [{'box': [x1, y1, x2, y2], 'confidence': score}, ...]"""
        results = self.model(frame, imgsz=640, conf=0.35, verbose=False)
        r = results[0]
        detections = []
        for box in r.boxes:
            xyxy = box.xyxy.cpu().numpy().flatten().tolist()
            conf = float(box.conf.cpu().numpy())
            detections.append({'box': xyxy, 'confidence': conf})
        return detections


class HaarFaceDetector:
    def __init__(self):
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        if not os.path.exists(cascade_path):
            raise FileNotFoundError('Haar cascade file not found in OpenCV')
        self.detector = cv2.CascadeClassifier(cascade_path)
        print('[Haar] Loaded haarcascade_frontalface_default.xml')

    def detect(self, frame):
        """Returns list of dicts: [{'box': [x1, y1, x2, y2], 'confidence': 1.0}, ...]"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        detections = []
        for (x, y, w, h) in faces:
            detections.append({'box': [x, y, x + w, y + h], 'confidence': 1.0})
        return detections


def get_detector():
    global detector
    with detector_lock:
        if detector is None:
            if YOLO_WEIGHTS and os.path.exists(YOLO_WEIGHTS):
                try:
                    detector = YOLOFaceDetector(YOLO_WEIGHTS)
                except Exception as e:
                    print(f'Failed to load YOLO: {e}, falling back to Haar cascade')
                    detector = HaarFaceDetector()
            else:
                detector = HaarFaceDetector()
        return detector


@app.route('/')
def serve_index():
    """Serve index.html"""
    return send_from_directory('.', 'index.html')


@app.route('/<path:filename>')
def serve_static(filename):
    """Serve static files (CSS, JS, etc)"""
    return send_from_directory('.', filename)


@app.route('/api/detect', methods=['POST'])
def detect_faces():
    """
    Expects JSON: {'frame': '<base64-encoded-frame>', 'mirror': true/false}
    Returns: {'detections': [{'box': [...], 'confidence': ...}, ...], 'time_ms': ...}
    """
    try:
        data = request.get_json()
        if not data or 'frame' not in data:
            return jsonify({'error': 'Missing frame data'}), 400

        frame_b64 = data['frame']
        mirror = data.get('mirror', False)

        # Decode base64 frame
        frame_bytes = base64.b64decode(frame_b64)
        nparr = np.frombuffer(frame_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if frame is None:
            return jsonify({'error': 'Failed to decode frame'}), 400

        if mirror:
            frame = cv2.flip(frame, 1)

        # Detect
        start = time.time()
        detector_instance = get_detector()
        detections = detector_instance.detect(frame)
        elapsed_ms = (time.time() - start) * 1000

        return jsonify({
            'detections': detections,
            'time_ms': elapsed_ms,
            'status': 'ok'
        })

    except Exception as e:
        print(f'Error in /api/detect: {e}')
        return jsonify({'error': str(e)}), 500


@app.route('/api/config', methods=['GET'])
def get_config():
    """Return configuration info"""
    detector_instance = get_detector()
    detector_type = 'YOLO' if isinstance(detector_instance, YOLOFaceDetector) else 'Haar Cascade'
    return jsonify({
        'detector_type': detector_type,
        'weights': YOLO_WEIGHTS if isinstance(detector_instance, YOLOFaceDetector) else None
    })


if __name__ == '__main__':
    print('\n=== Face Detection Backend ===')
    print('Starting Flask server...')
    print('Open http://localhost:5000 in your browser')
    print('\nPress Ctrl+C to stop\n')
    app.run(debug=False, host='0.0.0.0', port=5000, threaded=True)

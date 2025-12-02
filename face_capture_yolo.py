#!/usr/bin/env python3
"""
face_capture_yolo.py

Real-time face detector using YOLO weights (if provided) with OpenCV camera preview.
- Primary: use Ultralytics YOLO (user supplies YOLO face weights file, e.g. yolov8n-face.pt)
- Fallback: OpenCV Haar Cascade (built-in) for face detection if YOLO not available

Usage:
    python face_capture_yolo.py            # uses Haar cascade fallback
    python face_capture_yolo.py --weights /path/to/yolov8-face.pt

Dependencies:
    pip install opencv-python numpy
    # If you want to use YOLO (recommended for better accuracy), also install:
    pip install ultralytics

Notes:
- If you supply YOLO weights, the script will attempt to load them with Ultralytics YOLO.
- If you don't have a YOLO face model, you can still run the fallback Haar-cascade detector.

"""

import argparse
import time
import os
import sys

import cv2
import numpy as np


def draw_boxes(frame, boxes, scores=None, labels=None, color=(0, 255, 0), thickness=2):
    h, w = frame.shape[:2]
    for i, box in enumerate(boxes):
        x1, y1, x2, y2 = [int(v) for v in box]
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness)
        txt = ''
        if labels is not None:
            txt = str(labels[i])
        if scores is not None:
            score = scores[i]
            if txt:
                txt = f"{txt}: {score:.2f}"
            else:
                txt = f"{score:.2f}"
        if txt:
            cv2.putText(frame, txt, (x1, max(20, y1 - 6)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)


class YOLOFaceDetector:
    def __init__(self, weights_path, device='cpu'):
        # Lazy import ultralytics to keep fallback working even if ultralytics not installed
        try:
            from ultralytics import YOLO
        except Exception as e:
            raise RuntimeError('Ultralytics not installed. Run: pip install ultralytics') from e
        if not os.path.exists(weights_path):
            raise FileNotFoundError(f'YOLO weights not found: {weights_path}')
        self.model = YOLO(weights_path)

    def detect(self, frame):
        # Ultralytics accepts BGR frames; results = model(frame)
        results = self.model(frame, imgsz=640, conf=0.35, verbose=False)
        # results may be a list (for batch); take first
        r = results[0]
        boxes = []
        scores = []
        for box in r.boxes:
            xyxy = box.xyxy.cpu().numpy().flatten()
            conf = float(box.conf.cpu().numpy()) if hasattr(box, 'conf') else float(box.conf)
            boxes.append(xyxy.tolist())
            scores.append(conf)
        return boxes, scores


class HaarFaceDetector:
    def __init__(self):
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        if not os.path.exists(cascade_path):
            raise FileNotFoundError('Haar cascade file not found in your OpenCV installation')
        self.detector = cv2.CascadeClassifier(cascade_path)

    def detect(self, frame):
        # convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        boxes = []
        scores = []
        for (x, y, w, h) in faces:
            boxes.append([x, y, x + w, y + h])
            scores.append(1.0)
        return boxes, scores


def run_camera(detector, source=0, mirror=True):
    cap = cv2.VideoCapture(source, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print('ERROR: Cannot open camera. Check device index or permissions.')
        return

    last_time = time.time()
    fps = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            print('ERROR: Failed to read frame from camera')
            break

        if mirror:
            frame = cv2.flip(frame, 1)

        # Detect faces
        try:
            boxes, scores = detector.detect(frame)
        except Exception as e:
            cv2.putText(frame, f'Detection error: {e}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            boxes, scores = [], []

        # Draw boxes
        draw_boxes(frame, boxes, scores)

        # FPS
        now = time.time()
        dt = now - last_time
        if dt > 0:
            fps = 0.9 * fps + 0.1 * (1.0 / dt) if fps else 1.0 / dt
        last_time = now
        cv2.putText(frame, f'FPS: {fps:.1f}', (10, frame.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

        cv2.imshow('Face Capture (YOLO)', frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == 27:
            break
        elif key == ord('c'):
            # capture and save
            out_path = f'capture_{int(time.time())}.jpg'
            cv2.imwrite(out_path, frame)
            print('Saved', out_path)

    cap.release()
    cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser(description='Real-time face capture using YOLO or Haar cascade')
    parser.add_argument('--weights', type=str, default=None, help='Path to YOLO weights (e.g. yolov8n-face.pt)')
    parser.add_argument('--source', type=int, default=0, help='Camera source index')
    parser.add_argument('--no-mirror', action='store_true', help='Disable mirror flip of the preview')
    args = parser.parse_args()

    detector = None
    if args.weights:
        try:
            detector = YOLOFaceDetector(args.weights)
            print('Using YOLO detector with weights:', args.weights)
        except Exception as e:
            print('Failed to initialize YOLO detector:', e)
            print('Falling back to Haar cascade detector')

    if detector is None:
        detector = HaarFaceDetector()
        print('Using Haar cascade fallback detector')

    run_camera(detector, source=args.source, mirror=not args.no_mirror)


if __name__ == '__main__':
    main()

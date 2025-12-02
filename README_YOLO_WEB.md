# YOLO Face Detection - Web Integration Guide

Sekarang website Anda terhubung dengan backend YOLO untuk deteksi wajah real-time!

## Arsitektur

```
Browser (http://localhost:5000)
    ↓ (mengirim frame JPEG base64)
Flask Backend (app.py)
    ↓ (proses dengan YOLO atau Haar Cascade)
    → Mengembalikan JSON dengan detections
    ↓ (browser draw bounding boxes)
Video Preview dengan kotak deteksi
```

## Instalasi & Setup

### 1. Install Dependencies

```powershell
cd "D:\SEMESTER 5\Computer Vision\TUGAS 1 PRA UTS\face-capture-studio"
pip install -r requirements.txt
```

**Opsional:** Jika ingin menggunakan YOLO (lebih akurat):
```powershell
pip install ultralytics
```

### 2. Jalankan Backend Flask

```powershell
python app.py
```

Output akan terlihat seperti:
```
=== Face Detection Backend ===
Starting Flask server...
Open http://localhost:5000 in your browser

Press Ctrl+C to stop
```

### 3. Buka Browser

Buka browser dan navigasi ke: **http://localhost:5000**

Anda akan melihat:
- Live video preview dari kamera
- Kotak hijau otomatis mendeteksi wajah
- Tombol capture, download, dll

## Menggunakan YOLO (Recommended)

### A. Dengan YOLO Weights Lokal

1. Dapatkan bobot YOLO face (contoh: `yolov8n-face.pt`)
2. Letakkan di folder project, misalnya `models/yolov8n-face.pt`
3. Edit `app.py` baris awal:
```python
YOLO_WEIGHTS = './models/yolov8n-face.pt'  # Set path ke bobot Anda
```
4. Jalankan ulang `python app.py`

### B. Mengunduh YOLO Weights

Anda bisa dapatkan dari:
- **Ultralytics YOLO (official)**: https://github.com/ultralytics/yolov8
  - Model face detection: cari `yolov8n-face.pt` atau `yolov8m-face.pt`
- **YOLOv5-Face**: https://github.com/deepcognition/yolov5-face
- **Public models**: Cari di Hugging Face atau GitHub

Setelah download, letakkan di folder `models/` dan atur path di `app.py`.

## Fallback ke Haar Cascade

Jika Anda tidak punya YOLO weights atau ingin menggunakan Haar Cascade:
- Script sudah include Haar Cascade secara otomatis
- Hasil deteksi sedikit kurang akurat tapi bekerja tanpa model tambahan

## API Endpoints

### POST /api/detect
```json
Request:
{
  "frame": "base64-encoded-jpeg",
  "mirror": false
}

Response:
{
  "detections": [
    {"box": [x1, y1, x2, y2], "confidence": 0.95},
    {"box": [x1, y1, x2, y2], "confidence": 0.87}
  ],
  "time_ms": 45.2,
  "status": "ok"
}
```

### GET /api/config
```json
Response:
{
  "detector_type": "YOLO" atau "Haar Cascade",
  "weights": "/path/to/weights" atau null
}
```

## Troubleshooting

### 1. Error: "Backend may be offline"
- Pastikan Flask server running: `python app.py`
- Pastikan browser membuka http://localhost:5000 (bukan http://127.0.0.1:5000)

### 2. Error: "Ultralytics not installed"
```powershell
pip install ultralytics
```

### 3. Deteksi lambat
- Gunakan model YOLO yang lebih kecil (nano) untuk lebih cepat
- Kurangi ukuran frame yang dikirim (sekarang 0.8 JPEG quality)
- Sesuaikan imgsz di `app.py` (ubah dari 640 ke 480)

### 4. Deteksi tidak akurat
- Gunakan YOLO weights daripada Haar Cascade
- Pastikan lighting cukup di ruangan Anda
- Coba sesuaikan `conf` threshold di `app.py` (default 0.35)

## Deploy ke Production

### Option 1: Gunakan Gunicorn (Linux/Mac)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Option 2: Gunakan Waitress (Windows)
```powershell
pip install waitress
waitress-serve --port=5000 app:app
```

### Option 3: Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

## File Structure

```
face-capture-studio/
  ├── app.py              # Flask backend (YOLO detection)
  ├── script.js           # Frontend (send frames to backend)
  ├── index.html          # UI
  ├── styles.css          # Styling
  ├── face_capture_yolo.py # Standalone CLI tool
  ├── requirements.txt    # Python dependencies
  ├── models/             # Folder untuk YOLO weights (opsional)
  │   └── yolov8n-face.pt
  └── README_YOLO_WEB.md  # File ini
```

## Next Steps

1. **Test Haar Cascade**: Jalankan `python app.py` sekarang tanpa YOLO weights
2. **Upgrade ke YOLO**: Dapatkan bobot YOLO dan set path di `app.py`
3. **Deploy**: Host Flask di server cloud (AWS, Heroku, Vercel, dll)
4. **Custom Model**: Train YOLO Anda sendiri untuk face detection yang lebih akurat

---

**Ada pertanyaan?** Buka console browser (F12) untuk lihat debug logs dari frontend, atau lihat terminal Flask untuk server logs.

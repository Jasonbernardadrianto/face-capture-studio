# 📚 Code Examples & Learning Material

## Kode-Kode Penting yang Perlu Dipahami

---

## 1. Membuka Akses Kamera (getUserMedia API)

### Kode Dasar:
```javascript
async function accessCamera() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({
            video: true,  // Aktifkan video
            audio: false  // Matikan audio
        });
        
        const video = document.getElementById('video');
        video.srcObject = stream;
        
    } catch (error) {
        console.error('Gagal akses kamera:', error);
    }
}
```

### Kode dengan Options:
```javascript
const constraints = {
    video: {
        width: { ideal: 1280 },     // Resolusi ideal
        height: { ideal: 720 },
        facingMode: 'user'          // Front camera
    },
    audio: false
};

const stream = await navigator.mediaDevices.getUserMedia(constraints);
```

### Penjelasan:
- `getUserMedia()` - Minta akses device (camera/mic)
- `video: true` - Gunakan video input
- `audio: false` - Jangan gunakan audio
- `facingMode: 'user'` - Gunakan front camera
- `stream` - Object yang contains video tracks

---

## 2. Loading Face Detection Models

### Kode dari Aplikasi:
```javascript
async function loadModels() {
    const modelsUrl = 'https://cdn.jsdelivr.net/npm/face-api.js@0.22.2/weights';
    
    // Load semua models secara parallel
    await Promise.all([
        faceapi.nets.tinyFaceDetector.loadFromUri(modelsUrl),
        faceapi.nets.faceLandmark68Net.loadFromUri(modelsUrl),
        faceapi.nets.faceExpressionNet.loadFromUri(modelsUrl),
        faceapi.nets.faceRecognitionNet.loadFromUri(modelsUrl),
        faceapi.nets.ageGenderNet.loadFromUri(modelsUrl)
    ]);
}
```

### Penjelasan Models:
| Model | Fungsi | Size |
|-------|--------|------|
| tinyFaceDetector | Deteksi kehadiran wajah | 168 KB |
| faceLandmark68Net | Deteksi 68 titik wajah | 53 KB |
| faceExpressionNet | Analisis ekspresi wajah | 82 KB |
| faceRecognitionNet | Generate face descriptor | 30 MB |
| ageGenderNet | Estimasi umur & gender | 16 KB |

---

## 3. Real-time Face Detection

### Kode Deteksi Wajah:
```javascript
async function detectFaces() {
    // Deteksi semua wajah dalam video
    const detections = await faceapi
        .detectAllFaces(video, new faceapi.TinyFaceDetectorOptions())
        .withFaceLandmarks()
        .withFaceExpressions()
        .withAgeAndGender();
    
    console.log('Detections:', detections);
    
    // Loop terus
    requestAnimationFrame(detectFaces);
}
```

### Struktur Detection Object:
```javascript
{
    detection: {
        box: {
            x: 150,      // Posisi X
            y: 100,      // Posisi Y
            width: 200,  // Lebar box
            height: 250  // Tinggi box
        },
        score: 0.95     // Confidence (0-1)
    },
    landmarks: [...],   // 68 facial landmark points
    expressions: {
        neutral: 0.8,
        happy: 0.1,
        sad: 0.05,
        // ... 7 expressions total
    },
    age: 25,
    gender: 'male'
}
```

### Cara Mengakses Detection:
```javascript
if (detections.length > 0) {
    const firstFace = detections[0];
    
    // Bounding box
    const box = firstFace.detection.box;
    console.log(`Face at: (${box.x}, ${box.y}) size: ${box.width}x${box.height}`);
    
    // Confidence
    const confidence = firstFace.detection.score;
    console.log(`Confidence: ${(confidence * 100).toFixed(2)}%`);
    
    // Estimasi usia & gender
    console.log(`Age: ${firstFace.age.toFixed(0)}`);
    console.log(`Gender: ${firstFace.gender}`);
    
    // Ekspresi
    const expressions = firstFace.expressions;
    const topExpression = Object.keys(expressions).reduce((a, b) => 
        expressions[a] > expressions[b] ? a : b
    );
    console.log(`Expression: ${topExpression}`);
}
```

---

## 4. Capture Foto dari Video

### Kode Capture:
```javascript
function capturePhoto() {
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const ctx = canvas.getContext('2d');
    
    // Set canvas size sama dengan video
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    
    // Draw video ke canvas
    ctx.drawImage(video, 0, 0);
    
    // Convert ke image data
    const imageData = canvas.toDataURL('image/jpeg', 0.95);
    
    return imageData;  // Base64 string
}
```

### Cara Menggunakan Hasil Capture:
```javascript
// Display di image element
const img = document.getElementById('myImage');
img.src = imageData;  // imageData dari capturePhoto()

// Download file
function downloadImage(imageData) {
    const link = document.createElement('a');
    link.href = imageData;
    link.download = 'photo.jpg';
    link.click();
}

downloadImage(imageData);
```

### Mirror/Flip Image:
```javascript
function captureMirroredPhoto() {
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const ctx = canvas.getContext('2d');
    
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    
    // Flip horizontally
    ctx.save();
    ctx.scale(-1, 1);
    ctx.drawImage(video, -canvas.width, 0, canvas.width, canvas.height);
    ctx.restore();
    
    return canvas.toDataURL('image/jpeg', 0.95);
}
```

---

## 5. Drawing Detection Box di Canvas

### Draw Bounding Box:
```javascript
function drawDetections(canvas, detections) {
    const ctx = canvas.getContext('2d');
    
    detections.forEach(detection => {
        const box = detection.detection.box;
        
        // Draw rectangle
        ctx.strokeStyle = '#00FF00';
        ctx.lineWidth = 3;
        ctx.strokeRect(box.x, box.y, box.width, box.height);
        
        // Draw text
        const confidence = (detection.detection.score * 100).toFixed(0);
        ctx.fillStyle = '#00FF00';
        ctx.font = '16px Arial';
        ctx.fillText(`Confidence: ${confidence}%`, box.x, box.y - 10);
    });
}
```

### Draw Landmarks:
```javascript
function drawLandmarks(canvas, detections) {
    const ctx = canvas.getContext('2d');
    
    detections.forEach(detection => {
        const landmarks = detection.landmarks;
        
        // Draw setiap landmark point
        landmarks.forEach(landmark => {
            ctx.fillStyle = '#00FF00';
            ctx.beginPath();
            ctx.arc(landmark.x, landmark.y, 4, 0, 2 * Math.PI);
            ctx.fill();
        });
    });
}
```

---

## 6. Event Handling & Button Controls

### Button Click Events:
```javascript
document.getElementById('captureBtn').addEventListener('click', () => {
    console.log('Capture button clicked');
    const photo = capturePhoto();
    displayPhoto(photo);
});

document.getElementById('downloadBtn').addEventListener('click', () => {
    console.log('Download button clicked');
    downloadImage(capturedImageData);
});

document.getElementById('resetBtn').addEventListener('click', () => {
    console.log('Reset button clicked');
    location.reload();  // Reload halaman
});
```

### Enable/Disable Button:
```javascript
const captureBtn = document.getElementById('captureBtn');

// Disable sampai kamera ready
captureBtn.disabled = true;

// Enable ketika kamera ready
video.onloadedmetadata = () => {
    captureBtn.disabled = false;
    console.log('Camera ready!');
};
```

---

## 7. Error Handling

### Try-Catch Pattern:
```javascript
async function safeGetCamera() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({
            video: true
        });
        console.log('Camera accessed successfully');
        return stream;
        
    } catch (error) {
        console.error('Error:', error.name);
        
        if (error.name === 'NotAllowedError') {
            alert('Anda menolak akses kamera!');
        } else if (error.name === 'NotFoundError') {
            alert('Kamera tidak ditemukan!');
        } else if (error.name === 'NotReadableError') {
            alert('Kamera sedang digunakan aplikasi lain!');
        }
    }
}
```

### Permission Check:
```javascript
async function checkCameraPermission() {
    try {
        const result = await navigator.permissions.query({ 
            name: 'camera' 
        });
        
        console.log('Camera permission status:', result.state);
        // Result: 'granted', 'denied', 'prompt'
        
    } catch (error) {
        console.log('Permissions API not supported');
    }
}
```

---

## 8. Performance Optimization

### Throttle Detection:
```javascript
let lastDetection = 0;
const DETECTION_INTERVAL = 100;  // 100ms

async function throttledDetectFaces() {
    const now = Date.now();
    
    if (now - lastDetection > DETECTION_INTERVAL) {
        lastDetection = now;
        await detectFaces();
    }
    
    requestAnimationFrame(throttledDetectFaces);
}
```

### Resize Video untuk Speed:
```javascript
const options = new faceapi.TinyFaceDetectorOptions({
    inputSize: 224,          // Smaller = faster, Default: 416
    scoreThreshold: 0.5      // Confidence threshold
});

const detections = await faceapi
    .detectAllFaces(video, options);
```

---

## 9. Browser Compatibility Check

### Feature Detection:
```javascript
// Check WebRTC support
if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
    alert('Browser Anda tidak support WebRTC!');
}

// Check Canvas support
const canvas = document.createElement('canvas');
if (!canvas.getContext) {
    alert('Browser Anda tidak support Canvas!');
}

// Check IndexedDB (for local storage)
if (!window.indexedDB) {
    console.warn('IndexedDB tidak support');
}
```

---

## 10. Complete Mini Example

Aplikasi sederhana hanya 50 baris:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Simple Face Capture</title>
</head>
<body>
    <video id="video" width="640" height="480"></video>
    <canvas id="canvas"></canvas>
    <button onclick="capture()">Capture</button>
    <img id="photo">
    
    <script async src="https://cdn.jsdelivr.net/npm/face-api.js@0.22.2/dist/face-api.min.js"></script>
    
    <script>
        let stream;
        
        async function init() {
            // Load models
            const modelsUrl = 'https://cdn.jsdelivr.net/npm/face-api.js@0.22.2/weights';
            await faceapi.nets.tinyFaceDetector.loadFromUri(modelsUrl);
            
            // Get camera
            stream = await navigator.mediaDevices.getUserMedia({ video: true });
            document.getElementById('video').srcObject = stream;
        }
        
        function capture() {
            const video = document.getElementById('video');
            const canvas = document.getElementById('canvas');
            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;
            
            canvas.getContext('2d').drawImage(video, 0, 0);
            document.getElementById('photo').src = canvas.toDataURL();
        }
        
        init();
    </script>
</body>
</html>
```

---

## 📖 Referensi & Resources

### Official Docs:
- [face-api.js GitHub](https://github.com/vladmandic/face-api)
- [TensorFlow.js](https://js.tensorflow.org/)
- [MDN WebRTC](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API)

### Tutorials:
- [Face Detection with ML.js](https://github.com/ml5js/ml5-library)
- [TensorFlow.js Face Detection](https://github.com/tensorflow/tfjs-models)
- [WebRTC Tutorial](https://www.html5rocks.com/en/tutorials/webrtc/basics/)

---

**Semoga code examples ini membantu Anda belajar Computer Vision!** 🚀

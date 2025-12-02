// Global Variables
let stream = null;
let capturedImageData = null;
let detectionRunning = false;
let serverUrl = 'http://localhost:5000';  // Backend URL - adjust if needed

// DOM Elements
const video = document.getElementById('video');
const canvas = document.getElementById('canvas');
const ctx = canvas ? canvas.getContext('2d') : null;
const captureBtn = document.getElementById('captureBtn');
const retakeBtn = document.getElementById('retakeBtn');
const downloadBtn = document.getElementById('downloadBtn');
const refreshBtn = document.getElementById('refreshBtn');
const capturedImage = document.getElementById('capturedImage');
const noImageText = document.getElementById('noImageText');
const faceDetectionBox = document.getElementById('face-detection');
const resultContainer = document.getElementById('result-container');

// Initialize Application
async function initApp() {
    try {
        console.log('Initializing Face Capture Studio with YOLO Backend...');
        
        // Request camera access
        await startCamera();
        
        // Setup event listeners
        setupEventListeners();
        
        // Start face detection loop
        detectFaces();
        
    } catch (error) {
        console.error('Initialization error:', error);
        if (error && (error.name === 'NotAllowedError' || error.name === 'PermissionDeniedError')) {
            alert('Izin kamera ditolak. Silakan izinkan akses kamera di pengaturan browser dan muat ulang halaman.');
        } else if (error && error.message && error.message.includes('device')) {
            alert('Tidak dapat mengakses perangkat kamera. Pastikan kamera tersambung dan tidak digunakan aplikasi lain.');
        } else {
            alert('Terjadi kesalahan saat inisialisasi: ' + (error.message || error));
        }
    }
}



// Start Camera Stream
async function startCamera() {
    try {
        console.log('Requesting camera access...');
        
        stream = await navigator.mediaDevices.getUserMedia({
            video: {
                width: { ideal: 1280 },
                height: { ideal: 720 },
                facingMode: 'user'
            }
        });
        
        video.srcObject = stream;
        
        // Setup canvas size when video is loaded
        video.onloadedmetadata = () => {
            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;
            captureBtn.disabled = false;
            console.log(`Camera started: ${video.videoWidth}x${video.videoHeight}`);
        };
        
    } catch (error) {
        console.error('Camera access error:', error);
        throw error;
    }
}

// Detect Faces in Real-time (send frames to backend)
async function detectFaces() {
    try {
        // Wait until video dimensions are available
        if (!video || video.videoWidth === 0 || video.videoHeight === 0) {
            requestAnimationFrame(detectFaces);
            return;
        }

        // Skip if already processing a frame
        if (detectionRunning) {
            requestAnimationFrame(detectFaces);
            return;
        }

        detectionRunning = true;

        // Draw current video frame to hidden canvas
        ctx.save();
        ctx.scale(-1, 1);
        ctx.drawImage(video, -canvas.width, 0, canvas.width, canvas.height);
        ctx.restore();

        // Convert canvas to base64 JPEG
        const frameBase64 = canvas.toDataURL('image/jpeg', 0.8).split(',')[1];

        // Send to backend for detection
        const response = await fetch(`${serverUrl}/api/detect`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                frame: frameBase64,
                mirror: false  // We already mirrored above
            })
        });

        if (!response.ok) {
            throw new Error(`Backend error: ${response.status}`);
        }

        const result = await response.json();
        const detections = result.detections || [];

        // Draw bounding boxes
        if (detections.length > 0) {
            const displaySize = { width: video.videoWidth, height: video.videoHeight };
            
            // Draw all detections
            for (let i = 0; i < detections.length; i++) {
                const det = detections[i];
                const [x1, y1, x2, y2] = det.box;
                const w = x2 - x1;
                const h = y2 - y1;

                // If video was mirrored before sending, we need to flip X back for display
                const mirroredX = displaySize.width - x2;
                const offsetX = mirroredX;
                const offsetY = y1;

                faceDetectionBox.style.display = 'block';
                faceDetectionBox.style.width = w + 'px';
                faceDetectionBox.style.height = h + 'px';
                faceDetectionBox.style.left = offsetX + 'px';
                faceDetectionBox.style.top = offsetY + 'px';
                faceDetectionBox.classList.add('detected');

                // For now, show only first detection (to avoid overlapping boxes)
                break;
            }
        } else {
            faceDetectionBox.classList.remove('detected');
            faceDetectionBox.style.display = 'none';
        }

    } catch (err) {
        console.error('Face detection error:', err);
        // Don't spam; just log occasionally
        if (Math.random() < 0.1) {
            console.warn('Detection backend may be offline. Check if Flask app is running on', serverUrl);
        }
    } finally {
        detectionRunning = false;
    }

    requestAnimationFrame(detectFaces);
}

// Capture Photo
function capturePhoto() {
    try {
        // Draw current video frame to canvas
        ctx.save();
        ctx.scale(-1, 1);
        ctx.drawImage(video, -canvas.width, 0, canvas.width, canvas.height);
        ctx.restore();

        // Get image data
        capturedImageData = canvas.toDataURL('image/jpeg', 0.95);

        // Display captured image
        capturedImage.src = capturedImageData;
        capturedImage.style.display = 'block';
        noImageText.style.display = 'none';

        // Update buttons
        captureBtn.style.display = 'none';
        retakeBtn.style.display = 'inline-block';
        downloadBtn.style.display = 'inline-block';
        refreshBtn.style.display = 'none';

        // Hide face detection box
        faceDetectionBox.style.display = 'none';

        // Stop camera
        stopCamera();

        console.log('Photo captured successfully!');
    } catch (error) {
        console.error('Error capturing photo:', error);
        alert('Gagal mengambil foto. Silakan coba lagi.');
    }
}

// Retake Photo
async function retakePhoto() {
    try {
        // Reset image display
        capturedImage.style.display = 'none';
        noImageText.style.display = 'block';
        capturedImageData = null;

        // Reset buttons
        captureBtn.style.display = 'inline-block';
        retakeBtn.style.display = 'none';
        downloadBtn.style.display = 'none';
        refreshBtn.style.display = 'inline-block';

        // Restart camera
        await startCamera();
        detectFaces();

        console.log('Retake mode activated');
    } catch (error) {
        console.error('Error during retake:', error);
        alert('Gagal mengaktifkan ulang kamera.');
    }
}

// Download Photo
function downloadPhoto() {
    if (!capturedImageData) {
        alert('Tidak ada foto untuk diunduh.');
        return;
    }

    const link = document.createElement('a');
    link.href = capturedImageData;
    link.download = `face-capture-${new Date().getTime()}.jpg`;
    link.click();

    console.log('Photo downloaded');
}

// Stop Camera Stream
function stopCamera() {
    if (stream) {
        stream.getTracks().forEach(track => {
            track.stop();
        });
        stream = null;
    }
}

// Refresh Camera
async function refreshCamera() {
    try {
        stopCamera();
        await startCamera();
        console.log('Camera refreshed');
    } catch (error) {
        console.error('Error refreshing camera:', error);
        alert('Gagal me-refresh kamera.');
    }
}

// Setup Event Listeners
function setupEventListeners() {
    captureBtn.addEventListener('click', capturePhoto);
    retakeBtn.addEventListener('click', retakePhoto);
    downloadBtn.addEventListener('click', downloadPhoto);
    refreshBtn.addEventListener('click', refreshCamera);

    // Cleanup when leaving page
    window.addEventListener('beforeunload', () => {
        stopCamera();
    });
}

// Start App When Page Loads
document.addEventListener('DOMContentLoaded', initApp);

// Handle Visibility Change (pause/resume)
document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
        if (stream) {
            stream.getTracks().forEach(track => track.enabled = false);
        }
    } else {
        if (stream) {
            stream.getTracks().forEach(track => track.enabled = true);
        }
    }
});

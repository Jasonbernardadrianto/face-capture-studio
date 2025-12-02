# Face Capture Studio - CV Berbasis Web

Proyek tugas Computer Vision ini adalah aplikasi web untuk menangkap foto wajah langsung dari kamera laptop dengan fitur deteksi wajah real-time menggunakan teknologi Computer Vision.

## 📋 Daftar Isi
- [Fitur Utama](#fitur-utama)
- [Teknologi yang Digunakan](#teknologi-yang-digunakan)
- [Instalasi](#instalasi)
- [Cara Menggunakan](#cara-menggunakan)
- [Struktur File](#struktur-file)
- [Konsep Computer Vision](#konsep-computer-vision)
- [Browser Support](#browser-support)

## ✨ Fitur Utama

### 1. **Real-time Face Detection**
   - Deteksi wajah secara otomatis menggunakan face-api.js
   - Menampilkan kotak hijau yang mengelilingi wajah
   - Animasi pulse untuk feedback visual

### 2. **Pengambilan Foto**
   - Ambil foto langsung dari webcam
   - Hasil foto ditampilkan dengan cepat
   - Opsi untuk retake (mengulang pengambilan foto)

### 3. **Download Foto**
   - Unduh foto yang telah diambil dalam format JPEG
   - Filename otomatis dengan timestamp

### 4. **Profil CV**
   - Menampilkan informasi pribadi
   - Daftar keahlian di bidang Computer Vision

### 5. **Responsive Design**
   - Kompatibel dengan desktop, tablet, dan mobile
   - Interface yang user-friendly dan modern

## 🛠 Teknologi yang Digunakan

### Frontend Framework & Libraries
- **HTML5** - Struktur halaman
- **CSS3** - Styling dan animasi modern
- **Vanilla JavaScript** - Logika aplikasi tanpa framework

### Computer Vision & ML
- **face-api.js** - Library face detection dan recognition
- **TensorFlow.js** - Machine Learning di browser
- **Tiny Face Detector** - Model deteksi wajah yang ringan dan cepat

### Browser APIs
- **getUserMedia API** - Akses kamera/webcam
- **Canvas API** - Manipulasi dan pengambilan gambar
- **Fetch API** - Loading model face-api.js

### CDN & Resources
- **jsDelivr** - CDN untuk face-api.js dan models

## 📦 Instalasi

### Metode 1: Buka Langsung di Browser
1. Buka file `index.html` secara langsung di browser
2. Izinkan akses kamera ketika diminta

### Metode 2: Menggunakan Live Server (VS Code)
1. Buka folder proyek di VS Code
2. Install extension "Live Server"
3. Klik kanan pada `index.html` → "Open with Live Server"
4. Browser akan membuka otomatis di `http://127.0.0.1:5500`

### Metode 3: Menggunakan Python Server
```bash
# Python 3
python -m http.server 8000

# Atau Python 2
python -m SimpleHTTPServer 8000
```

Buka browser dan kunjungi `http://localhost:8000`

### Metode 4: Menggunakan Node.js (http-server)
```bash
npm install -g http-server
http-server .
```

## 🚀 Cara Menggunakan

1. **Buka Aplikasi**
   - Buka `index.html` di browser
   - Tunggu sampai models selesai dimuat

2. **Izinkan Akses Kamera**
   - Klik "Allow" ketika browser meminta izin akses kamera

3. **Deteksi Wajah**
   - Posisikan wajah Anda di depan kamera
   - Kotak hijau akan muncul saat wajah terdeteksi

4. **Ambil Foto**
   - Klik tombol "📷 Ambil Foto"
   - Foto akan ditangkap dan ditampilkan

5. **Opsi Setelah Foto**
   - **🔄 Ulangi**: Mengambil foto ulang
   - **💾 Unduh**: Menyimpan foto ke perangkat
   - **🔄 Refresh Kamera**: Memperbarui akses kamera

## 📁 Struktur File

```
face-capture-studio/
├── index.html          # File HTML utama
├── styles.css          # Styling dan layout
├── script.js           # Logika JavaScript
└── README.md           # Dokumentasi (file ini)
```

### Penjelasan File:

**index.html**
- Struktur HTML5 yang semantik
- Container untuk video preview dan hasil foto
- Tombol-tombol kontrol
- Informasi teknologi dan profil CV

**styles.css**
- Design modern dengan gradient background
- Grid layout responsif
- Animasi pulsa untuk face detection
- Media queries untuk mobile compatibility

**script.js**
- Inisialisasi aplikasi dan loading models
- Fungsi akses kamera (getUserMedia)
- Real-time face detection loop
- Capture, download, dan event handling

## 🧠 Konsep Computer Vision

### 1. Face Detection (Deteksi Wajah)
Face detection adalah proses mengidentifikasi kehadiran dan lokasi wajah manusia dalam suatu gambar atau video.

**Cara Kerja:**
- Menggunakan model neural network yang telah dilatih
- Menganalisis fitur-fitur wajah (mata, hidung, mulut, dll)
- Mengembalikan koordinat bounding box untuk setiap wajah

**Aplikasi Praktis:**
- Face unlock pada smartphone
- Social media photo tagging
- Security system dan surveillance

### 2. Face Landmarks (Titik-titik Wajah)
Mendeteksi 68 titik penting pada wajah untuk analisis lebih detail.

```
Bagian wajah yang terdeteksi:
- Dahi (15 titik)
- Mata (12 titik)
- Hidung (9 titik)
- Mulut (20 titik)
- Garis bawah wajah (17 titik)
```

### 3. Face Expression Recognition (Pengenalan Ekspresi)
Menganalisis ekspresi wajah manusia menjadi kategori:
- Netral
- Bahagia
- Sedih
- Marah
- Takut
- Jijik
- Terkejut

### 4. Age & Gender Estimation
Memperkirakan usia dan jenis kelamin berdasarkan fitur wajah.

### 5. Face Recognition (Pengenalan Wajah)
Membandingkan fitur wajah untuk identifikasi atau verifikasi.

## 🌐 Browser Support

| Browser | Versi | Status |
|---------|-------|--------|
| Chrome | 67+ | ✅ Full Support |
| Firefox | 55+ | ✅ Full Support |
| Safari | 11+ | ✅ Full Support |
| Edge | 79+ | ✅ Full Support |
| Opera | 54+ | ✅ Full Support |
| IE | - | ❌ Tidak Didukung |

### Requirement:
- **HTTPS** (atau localhost) untuk akses kamera
- **JavaScript enabled**
- **Modern browser** dengan dukungan WebRTC

## 🔐 Privacy & Security

- **Kamera hanya aktif saat aplikasi dibuka**
- **Tidak ada data yang dikirim ke server**
- **Semua pemrosesan dilakukan di client-side**
- **Foto hanya disimpan lokal pada perangkat Anda**

## 📊 Model yang Digunakan

### Tiny Face Detector
- **Ukuran Model**: ~350 KB
- **Kecepatan**: Sangat cepat (30+ fps)
- **Akurasi**: Baik untuk deteksi umum
- **Ideal untuk**: Real-time detection di browser

### Face Landmarks Net
- **Jumlah Titik**: 68 facial landmarks
- **Presisi**: Tinggi untuk analisis detail

### Face Expression Net
- **Jumlah Kategori**: 7 ekspresi
- **Akurasi**: ~85%

### Age & Gender Net
- **Prediksi**: Usia + Jenis Kelamin
- **Akurasi**: ~80%

## 🚫 Batasan & Limitasi

1. **Akurasi Face Detection**
   - Tingkat akurasi ~95% untuk wajah frontal
   - Menurun dengan sudut wajah ekstrem (>45 derajat)
   - Sulit mendeteksi wajah yang tertutup (masker, kacamata besar)

2. **Performa**
   - Tergantung spesifikasi perangkat
   - GPU acceleration dapat meningkatkan performa
   - Hanya bekerja di browser modern

3. **Privacy Concern**
   - Requires camera permissions
   - Tidak cocok untuk use-case dengan data sensitif

## 📚 Referensi & Learning Resources

### Dokumentasi
- [face-api.js GitHub](https://github.com/vladmandic/face-api)
- [TensorFlow.js Documentation](https://www.tensorflow.org/js)
- [MDN Web Docs - WebRTC](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API)

### Tutorial Belajar
- Face Detection basics
- TensorFlow.js untuk pemula
- HTML5 Canvas API
- Web APIs (getUserMedia, etc)

### Paper & Research
- "MTCNN: Joint Face Detection and Alignment using Multi-task Cascaded Convolutional Networks"
- "SSD: Single Shot MultiBox Detector"
- "Face Detection and Recognition with TensorFlow.js"

## 🎓 Pengembangan Lebih Lanjut

### Feature Ideas:
1. **Photo Gallery** - Simpan riwayat foto yang diambil
2. **Filter** - Tambahkan filter/effects pada foto
3. **Face Blur** - Blur otomatis untuk privacy
4. **Comparison** - Bandingkan dua foto wajah
5. **Database** - Simpan ke database (Firebase/Backend)
6. **Multiple Faces** - Deteksi dan capture multiple faces
7. **Video Recording** - Rekam video dengan face tracking
8. **3D Model** - Generate 3D face model

### Enhancement Teknis:
1. Menggunakan GPU acceleration
2. Implementasi web workers untuk processing
3. Offline mode dengan service workers
4. Progressive Web App (PWA)
5. Testing dengan unit tests
6. Dokumentasi API yang lebih detail

## 👨‍💻 Author Information

**Nama**: [Isikan Nama Anda]
**NIM**: [Isikan NIM Anda]
**Mata Kuliah**: Computer Vision
**Semester**: 5
**Universitas**: [Nama Universitas Anda]

## 📝 License

Proyek ini dibuat untuk keperluan pembelajaran dan dapat digunakan secara bebas.

## 💬 Pertanyaan & Support

Jika ada pertanyaan atau masalah:
1. Cek browser console untuk error messages
2. Pastikan camera permissions sudah diberikan
3. Gunakan browser yang lebih baru jika ada issues
4. Check internet connection untuk loading models

---

**Last Updated**: November 2025
**Version**: 1.0.0

Selamat mengerjakan tugas Computer Vision Anda! 🎓

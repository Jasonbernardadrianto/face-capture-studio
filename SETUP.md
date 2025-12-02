# ⚙️ SETUP & INSTALLATION GUIDE

## Berbagai Cara Membuka Aplikasi

---

## 📌 Metode 1: Direct Browser Open (Paling Mudah) ⭐

### Langkah-Langkah:
1. Buka **File Explorer** (Windows: Win+E)
2. Navigate ke folder: `d:\SEMESTER 5\Computer Vision\TUGAS 1 PRA UTS\face-capture-studio`
3. Cari file: `index.html`
4. **Double-click** pada `index.html`
5. Browser akan terbuka otomatis

### ✅ Kelebihan:
- Paling mudah & cepat
- Tidak perlu install apapun
- Works offline (setelah models di-cache)

### ⚠️ Kekurangan:
- File protocol (file://) mungkin ada limitation
- Beberapa features bisa limited

### Tested di Browser:
- ✅ Chrome (Recommended)
- ✅ Firefox
- ✅ Edge
- ✅ Safari

---

## 📌 Metode 2: VS Code Live Server (Recommended)

### Prerequisites:
- VS Code installed
- Live Server extension

### Install Live Server:
1. Buka **VS Code**
2. Go to **Extensions** (Ctrl+Shift+X)
3. Search: `Live Server`
4. Click **Install** (author: Ritwick Dey)

### Langkah-Langkah:
1. Buka folder project di VS Code:
   - File → Open Folder
   - Select: `face-capture-studio` folder
   
2. Right-click pada `index.html`

3. Select **"Open with Live Server"**

4. Browser otomatis membuka di `http://127.0.0.1:5500`

### ✅ Kelebihan:
- Hot reload (auto-refresh saat edit file)
- Full feature support
- Best development experience
- Port conflict unlikely

### ⚠️ Kekurangan:
- Butuh install extension
- Lebih heavy dibanding direct open

### Troubleshooting:
```
Jika tidak ada opsi "Open with Live Server":
1. Reload VS Code (Ctrl+R)
2. Atau install ulang extension
3. Atau click icon "Go Live" di bottom-right
```

---

## 📌 Metode 3: Python HTTP Server

### For Python 3.x:
```powershell
# Buka PowerShell di folder project
cd "d:\SEMESTER 5\Computer Vision\TUGAS 1 PRA UTS\face-capture-studio"

# Jalankan server
python -m http.server 8000

# Buka browser ke:
# http://localhost:8000
```

### For Python 2.x:
```powershell
cd "d:\SEMESTER 5\Computer Vision\TUGAS 1 PRA UTS\face-capture-studio"
python -m SimpleHTTPServer 8000
```

### Verifikasi Python terinstall:
```powershell
python --version
# atau
python3 --version
```

### ✅ Kelebihan:
- Simple & lightweight
- Good untuk testing
- Cross-platform
- Python sudah banyak installed

### ⚠️ Kekurangan:
- Perlu install Python (jika belum)
- Tidak ada auto-reload
- Port bisa conflict jika 8000 sudah terpakai

### Troubleshooting Port Conflict:
```powershell
# Gunakan port berbeda
python -m http.server 8001
# Buka: http://localhost:8001
```

---

## 📌 Metode 4: Node.js HTTP Server

### Prerequisites:
- Node.js installed
- npm (comes with Node.js)

### Installation:
```powershell
# Install http-server globally
npm install -g http-server

# Verify installation
http-server --version
```

### Langkah-Langkah:
```powershell
# Navigate ke project folder
cd "d:\SEMESTER 5\Computer Vision\TUGAS 1 PRA UTS\face-capture-studio"

# Start server
http-server

# Server akan jalan di:
# http://127.0.0.1:8080
# http://localhost:8080
```

### Custom Port:
```powershell
http-server -p 3000
# Buka: http://localhost:3000
```

### ✅ Kelebihan:
- Fast & reliable
- Good development server
- Easy configuration
- Popular tool

### ⚠️ Kekurangan:
- Perlu install Node.js
- 1x setup time

---

## 📌 Metode 5: Browser Drag & Drop

### Langkah-Langkah:
1. Open **Browser** (Chrome, Firefox, etc)
2. Open **File Manager** (Explorer)
3. Navigate ke: `face-capture-studio` folder
4. Find: `index.html`
5. **Drag & drop** ke browser window
6. File akan load di browser

### ✅ Kelebihan:
- Tidak perlu manual URL
- Very intuitive
- No setup needed

### ⚠️ Kekurangan:
- File protocol limitations
- May work differently di different browsers

---

## 📌 Metode 6: Windows Context Menu

### Setup (One-time):

1. **Open Command Prompt as Administrator**
   - Press Win+R
   - Type: `cmd`
   - Press Ctrl+Shift+Enter

2. **Create .reg file** (registry entry):
```cmd
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v "HideFileExt" /t REG_DWORD /d 0 /f
```

3. **Or manually add to registry:**
   - Open Registry Editor (regedit)
   - Navigate to: `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer`
   - Add custom action for .html files

### Setelah Setup:
- Right-click `index.html`
- Select "Open with Chrome" (atau browser pilihan)
- Selesai!

### ⚠️ Note:
- Metode ini complicated
- Recommend gunakan Metode 1-4 saja

---

## 🌐 Browser Requirements

### Minimum:
- Chrome 67+
- Firefox 55+
- Safari 11+
- Edge 79+

### Check Browser Version:
```
Chrome: Settings → About Chrome → Auto-update
Firefox: Help → About Firefox
Safari: Safari → About Safari
Edge: Help → About Microsoft Edge
```

### Features Required:
- ✅ WebRTC support (getUserMedia API)
- ✅ Canvas API support
- ✅ Fetch API (for model loading)
- ✅ Async/Await (ES2017)

### Check Browser Compatibility:
1. Buka: https://caniuse.com/
2. Search: "WebRTC"
3. Check your browser version

---

## 🔒 HTTPS vs HTTP vs File Protocol

### Local Testing (Recommended):
```
✅ http://localhost:8000
✅ http://127.0.0.1:8000
✅ file:///path/to/index.html (limited features)
```

### Production (Real Website):
```
✅ https://yourdomain.com
❌ http://yourdomain.com (tidak support camera)
❌ file:// protocol (tidak support)
```

### Why WebRTC Needs HTTPS/Localhost:
- Security policy dari browser
- Camera & mic adalah sensitive resources
- Only trusted origins (https + localhost) dapat access

---

## 🖥️ System Requirements

### Minimum:
- CPU: Any modern processor
- RAM: 2GB (4GB recommended)
- Storage: 100MB free
- Camera: Built-in atau USB webcam
- OS: Windows 10+, macOS 10.11+, Linux

### Recommended:
- CPU: Core i5 or better
- RAM: 8GB+
- GPU: For better performance
- Camera: HD (1080p) atau better
- Internet: Stable connection (for first load)

---

## 🐛 Common Installation Issues & Solutions

### Issue 1: "Cannot find Python"
```powershell
# Solution: Install Python
# Go to: https://www.python.org/downloads/
# Download & install (add to PATH!)

# Verify:
python --version
```

### Issue 2: "Port 8000 already in use"
```powershell
# Solution: Use different port
python -m http.server 8001

# Or: Find what's using port 8000
netstat -ano | findstr :8000

# Or: Kill the process
taskkill /PID <process_id> /F
```

### Issue 3: "Live Server not found"
```
Solution:
1. Reload VS Code: Ctrl+Shift+P → Developer: Reload Window
2. Re-install extension
3. Restart VS Code completely
```

### Issue 4: "Camera not working"
```
Solution:
1. Check camera permissions in browser
2. Check system camera permissions
3. Restart browser
4. Try different browser
5. Check camera is not in use by another app
```

### Issue 5: "Page loads but models take forever"
```
Solution:
1. Check internet connection
2. Wait 3-5 seconds (normal for first load)
3. Models cache di browser setelah first load
4. Try refresh page
5. Clear browser cache & try again
```

---

## 📊 Verification Checklist

Setelah setup, verify dengan checklist ini:

- [ ] Browser berhasil membuka `index.html`
- [ ] Halaman fully loaded (no console errors)
- [ ] Models sudah dimuat (~2-3 seconds)
- [ ] Camera permission request muncul
- [ ] Klik "Allow" dan camera working
- [ ] Live video stream visible
- [ ] Green box muncul saat wajah terdeteksi
- [ ] Button "Ambil Foto" clickable
- [ ] Capture foto berfungsi
- [ ] Foto bisa di-download
- [ ] Download file muncul di folder Downloads

Jika semua ✅, selamat! Setup berhasil! 🎉

---

## 🚀 Quick Access Shortcuts

### Create Windows Shortcut (Optional):

1. **Buka File Manager**
2. **Navigate ke project folder**
3. **Right-click index.html**
4. **Send to → Desktop (create shortcut)**
5. **Now you can double-click shortcut di desktop**

### OR Create Batch File (Windows):

Save sebagai `open_app.bat` di project folder:
```batch
@echo off
python -m http.server 8000
start http://localhost:8000
```

Double-click `open_app.bat` untuk auto-open! ⚡

---

## 📱 Mobile Setup

### iOS (iPhone/iPad):
1. Open Safari
2. Go to: `http://<your_computer_ip>:8000`
3. (Find IP: buka Command Prompt, type `ipconfig`, cari "IPv4 Address")

### Android:
1. Open Chrome
2. Go to: `http://<your_computer_ip>:8000`
3. Allow camera permission

### Note:
- Computer & mobile harus di same WiFi network
- OR use tunneling service (ngrok, localtunnel)

---

## ✅ Summary - Recommended Setup

### Untuk Pemula:
→ **Metode 1 (Direct Open)** - Simple & cepat

### Untuk Development/Learning:
→ **Metode 2 (Live Server)** - Best experience

### Untuk Server Testing:
→ **Metode 3 (Python) atau Metode 4 (Node.js)**

### Untuk Production:
→ Deploy ke server dengan HTTPS

---

## 📞 Need Help?

1. **Check this file first** - SETUP.md (file ini)
2. **Baca QUICK_START.md** - Troubleshooting section
3. **Cek TECHNICAL.md** - If coding related
4. **Open browser console** (F12) - Check for errors
5. **Search error message online** - Usually has solution

---

**Happy coding & learning! 🚀**

Jika setup berhasil, lanjut ke QUICK_START.md untuk mulai pakai aplikasi!

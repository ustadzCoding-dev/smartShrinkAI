# 📦 Installation Guide

> **Last Updated**: 2025-11-07  
> **Difficulty**: Beginner  
> **Time Required**: 15-20 minutes

Panduan lengkap instalasi SmartShrink AI di berbagai platform.

## 📋 Prerequisites

Sebelum instalasi, pastikan sistem Anda memiliki:

### Required

- **Python 3.8 atau lebih tinggi**
  - Download: https://www.python.org/downloads/
  - Verifikasi: `python --version`

- **Node.js 18 atau lebih tinggi**
  - Download: https://nodejs.org/
  - Verifikasi: `node --version`

- **Git**
  - Download: https://git-scm.com/
  - Verifikasi: `git --version`

### Optional (Highly Recommended)

- **FFmpeg** - Untuk kompresi video MP4
  - Windows: Download dari https://ffmpeg.org/download.html
  - Linux: `sudo apt install ffmpeg`
  - Mac: `brew install ffmpeg`
  - Verifikasi: `ffmpeg -version`

- **Ghostscript** - Untuk optimasi PDF
  - Windows: Download dari https://www.ghostscript.com/download/gsdnld.html
  - Linux: `sudo apt install ghostscript`
  - Mac: `brew install ghostscript`
  - Verifikasi: `gs --version`

## 🚀 Installation Steps

### Step 1: Clone Repository

```bash
# Clone repository
git clone https://github.com/ustadzCoding-dev/smartShrinkAI.git

# Masuk ke folder project
cd smartShrinkAI
```

### Step 2: Backend Setup

#### 2.1 Create Virtual Environment

**Windows:**
```bash
cd backend
python -m venv env
env\Scripts\activate
```

**Linux/Mac:**
```bash
cd backend
python3 -m venv env
source env/bin/activate
```

#### 2.2 Install Python Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Dependencies yang akan diinstall:**
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `Pillow` - Image processing
- `pikepdf` - PDF manipulation
- `python-multipart` - File upload support
- `brotli` - Brotli compression
- `slowapi` - Rate limiting
- `requests`, `lxml`, `bsdiff4`, dll.

#### 2.3 Initialize Database

```bash
# Database akan otomatis dibuat saat pertama kali run
# Atau bisa manual dengan:
python init_db.py
```

#### 2.4 Configure Environment Variables (Optional)

Buat file `.env` di folder `backend/`:

```bash
# backend/.env
API_KEYS=demo-key-123,your-custom-key
FRONTEND_ORIGINS=http://localhost:3000,https://yourdomain.com
MAX_FILE_SIZE_MB=500
```

#### 2.5 Test Backend

```bash
# Jalankan backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Buka browser ke `http://localhost:8000/docs` untuk melihat Swagger UI.

### Step 3: Frontend Setup

Buka terminal baru (jangan tutup terminal backend):

#### 3.1 Install Node Dependencies

```bash
cd frontend
npm install
```

**Dependencies yang akan diinstall:**
- `next` - Next.js framework
- `react` & `react-dom` - React library
- `tailwindcss` - CSS framework
- `axios` - HTTP client
- `react-dropzone` - File upload component
- `@fortawesome/react-fontawesome` - Icons

#### 3.2 Configure Environment Variables

Buat file `.env.local` di folder `frontend/`:

```bash
# frontend/.env.local
NEXT_PUBLIC_API_BASE=http://localhost:8000
```

#### 3.3 Test Frontend

```bash
npm run dev
```

Frontend akan berjalan di `http://localhost:3000`

### Step 4: Verify Installation

1. **Backend Health Check**
   ```bash
   curl http://localhost:8000/health
   ```
   Expected response: `{"status":"ok"}`

2. **Frontend Access**
   - Buka `http://localhost:3000` di browser
   - Anda harus melihat halaman upload SmartShrink AI

3. **Test Upload & Compress**
   - Upload file test (misalnya gambar atau PDF kecil)
   - Pilih metode "AI (Otomatis)"
   - Klik "Mulai Kompresi"
   - Download hasil

## 🐳 Docker Installation (Alternative)

Jika Anda prefer menggunakan Docker:

```bash
# Build dan run dengan docker-compose
docker-compose up -d

# Backend: http://localhost:8000
# Frontend: http://localhost:3000
```

Lihat [Docker Guide](../07-deployment/docker.md) untuk detail.

## 🔧 Platform-Specific Notes

### Windows

1. **Path Issues**: Pastikan Python dan Node.js ada di PATH
2. **PowerShell Execution Policy**: 
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```
3. **FFmpeg**: Extract dan tambahkan ke PATH environment variable

### Linux (Ubuntu/Debian)

```bash
# Install system dependencies
sudo apt update
sudo apt install python3-pip python3-venv nodejs npm ffmpeg ghostscript

# Install project
git clone https://github.com/yourusername/smart_shrink_AI.git
cd smart_shrink_AI
# ... lanjutkan dengan step 2 & 3
```

### macOS

```bash
# Install Homebrew jika belum ada
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install dependencies
brew install python node ffmpeg ghostscript

# Install project
git clone https://github.com/yourusername/smart_shrink_AI.git
cd smart_shrink_AI
# ... lanjutkan dengan step 2 & 3
```

## ⚠️ Common Issues

### Issue 1: Port Already in Use

**Error**: `Address already in use: 8000`

**Solution**:
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Issue 2: Module Not Found

**Error**: `ModuleNotFoundError: No module named 'fastapi'`

**Solution**:
```bash
# Pastikan virtual environment aktif
pip install -r requirements.txt
```

### Issue 3: FFmpeg Not Found

**Error**: `FileNotFoundError: ffmpeg not found`

**Solution**: Install FFmpeg dan pastikan ada di PATH. Restart terminal setelah instalasi.

### Issue 4: Permission Denied (Linux/Mac)

**Error**: `Permission denied: './storage'`

**Solution**:
```bash
chmod -R 755 storage/
```

## ✅ Post-Installation Checklist

- [ ] Backend berjalan di `http://localhost:8000`
- [ ] Frontend berjalan di `http://localhost:3000`
- [ ] Swagger UI accessible di `http://localhost:8000/docs`
- [ ] Test upload file berhasil
- [ ] Test kompresi berhasil
- [ ] Test download hasil berhasil
- [ ] FFmpeg terinstall (untuk video)
- [ ] Ghostscript terinstall (untuk PDF)

## 🎯 Next Steps

Setelah instalasi berhasil:

1. **[Quick Start Guide](quick-start.md)** - Pelajari cara menggunakan
2. **[Configuration](configuration.md)** - Kustomisasi konfigurasi
3. **[API Documentation](../03-api-documentation/endpoints.md)** - Explore API
---

**Next**: [Quick Start Guide →](quick-start.md)

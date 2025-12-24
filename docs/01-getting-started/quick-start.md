# 🚀 Quick Start Guide

> **Last Updated**: 2025-11-07  
> **Time Required**: 5 minutes  
> **Prerequisites**: [Installation](installation.md) completed

Panduan cepat untuk mulai menggunakan SmartShrink AI dalam 5 menit!

## 🎯 Goal

Di akhir panduan ini, Anda akan:
- ✅ Menjalankan backend dan frontend
- ✅ Upload file pertama
- ✅ Kompres file dengan AI
- ✅ Download hasil kompresi

## 📝 Step-by-Step

### Step 1: Start Backend (Terminal 1)

```bash
cd backend

# Aktifkan virtual environment
# Windows:
env\Scripts\activate
# Linux/Mac:
source env/bin/activate

# Jalankan backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

**Expected Output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

✅ Backend ready di `http://localhost:8000`

### Step 2: Start Frontend (Terminal 2)

Buka terminal baru:

```bash
cd frontend

# Jalankan frontend
npm run dev
```

**Expected Output:**
```
ready - started server on 0.0.0.0:3000, url: http://localhost:3000
```

✅ Frontend ready di `http://localhost:3000`

### Step 3: Open Web Interface

1. Buka browser
2. Navigate ke `http://localhost:3000`
3. Anda akan melihat halaman SmartShrink AI

### Step 4: Upload File

**Via Web Interface:**

1. Klik area upload atau drag & drop file
2. Pilih file (contoh: `test.pdf`, `photo.jpg`, `video.mp4`)
3. File akan otomatis terupload
4. Tunggu hingga muncul di daftar

**Supported Formats:**
- 📄 PDF (`.pdf`)
- 🖼️ Images (`.jpg`, `.png`, `.webp`, `.gif`)
- 🎥 Video (`.mp4`)
- 📊 Office (`.docx`, `.xlsx`, `.pptx`)
- 📝 Text (`.txt`, `.csv`, `.json`, `.xml`)

**File Size Limit:** Max 500MB per file

### Step 5: Choose Compression Method

Pilih metode kompresi dari dropdown:

- **🤖 AI (Otomatis)** ⭐ *Recommended* - AI memilih metode terbaik
- **📄 Ghostscript (PDF)** - Khusus untuk PDF
- **🗜️ Gzip** - Untuk text/markup files
- **⚡ Brotli** - Universal compression
- **🖼️ WebP** - Untuk gambar

**Recommendation:** Gunakan **AI (Otomatis)** untuk hasil terbaik!

### Step 6: Start Compression

1. Klik tombol **"Mulai Kompresi"**
2. Tunggu proses kompresi (biasanya 2-10 detik)
3. Progress bar akan menunjukkan status

### Step 7: Download Result

Setelah kompresi selesai:

1. Hasil akan muncul dengan statistik:
   - **Ukuran Sebelum**: Size original
   - **Ukuran Sesudah**: Size compressed
   - **Rasio Kompresi**: Persentase ukuran
   - **Metode**: Metode yang digunakan

2. Klik tombol **"Unduh"** untuk download file

3. File akan tersimpan di folder Downloads Anda

## 🎉 Success!

Selamat! Anda telah berhasil:
- ✅ Upload file
- ✅ Kompres dengan AI
- ✅ Download hasil

## 📊 Example Results

Berikut contoh hasil kompresi:

| File Type | Original Size | Compressed Size | Ratio | Method |
|-----------|--------------|-----------------|-------|--------|
| PDF Document | 5.2 MB | 1.8 MB | 34.6% | Ghostscript |
| JPEG Image | 3.1 MB | 0.9 MB | 29.0% | WebP |
| MP4 Video | 45 MB | 22 MB | 48.9% | FFmpeg |
| DOCX File | 2.5 MB | 1.9 MB | 76.0% | Office Optimize |
| JSON File | 850 KB | 95 KB | 11.2% | Gzip |

## 🔥 Quick Tips

### Tip 1: Batch Processing

Upload multiple files sekaligus:
1. Drag & drop beberapa file sekaligus
2. Semua file akan terupload
3. Klik "Mulai Kompresi" untuk kompres semua
4. Download hasil satu per satu

### Tip 2: Best Method for Each Format

- **PDF**: AI (Otomatis) atau Ghostscript
- **Images**: AI (Otomatis) atau WebP
- **Video**: AI (Otomatis) - akan gunakan FFmpeg
- **Office**: AI (Otomatis) - akan optimize images
- **Text/JSON**: Gzip atau Brotli

### Tip 3: Check Swagger UI

Explore API documentation di `http://localhost:8000/docs`

## 🧪 Try These Examples

### Example 1: Compress PDF

```bash
# Upload
curl -X POST "http://localhost:8000/upload" \
  -H "x-api-key: demo-key-123" \
  -F "file=@document.pdf"

# Response: {"file_id": "abc123", ...}

# Compress
curl -X POST "http://localhost:8000/compress" \
  -H "x-api-key: demo-key-123" \
  -F "file_id=abc123" \
  -F "method=ai"

# Download
curl -X GET "http://localhost:8000/download/abc123" \
  -H "x-api-key: demo-key-123" \
  --output compressed.pdf
```

### Example 2: Batch Compress

```bash
# Upload multiple files first, then:
curl -X POST "http://localhost:8000/batch_compress" \
  -H "x-api-key: demo-key-123" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {"file_id": "abc123", "method": "ai"},
      {"file_id": "def456", "method": "ai"},
      {"file_id": "ghi789", "method": "ai"}
    ]
  }'
```

## 🎓 What's Next?

Now that you're up and running:

1. **[Configuration Guide](configuration.md)** - Customize settings
2. **[API Documentation](../03-api-documentation/endpoints.md)** - Learn API
3. **[Features Guide](../04-features/)** - Explore advanced features
4. **[User Guide](../05-user-guide/)** - Master the interface

## 🐛 Troubleshooting

### Backend not starting?

```bash
# Check if port 8000 is already in use
# Windows:
netstat -ano | findstr :8000

# Linux/Mac:
lsof -i :8000
```

### Frontend not loading?

```bash
# Clear cache and reinstall
rm -rf node_modules .next
npm install
npm run dev
```

### Upload failing?

- Check file size (max 500MB)
- Check file format (see supported formats)
- Check API key in browser console

### Compression failing?

- For PDF: Install Ghostscript
- For Video: Install FFmpeg
- Check backend logs: `backend.log`
---

**Previous**: [← Installation](installation.md) | **Next**: [Configuration →](configuration.md)

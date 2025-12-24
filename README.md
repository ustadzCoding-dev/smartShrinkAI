# 🤖 SmartShrink AI

> **Think Smart, Shrink Smarter** - Kompresi file cerdas berbasis AI untuk berbagai format file

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8+-green.svg)](https://www.python.org/)
[![Next.js](https://img.shields.io/badge/Next.js-15-black.svg)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-teal.svg)](https://fastapi.tiangolo.com/)

## 📖 Overview

**SmartShrink AI** adalah aplikasi kompresi file modern yang menggunakan AI untuk memilih metode kompresi terbaik secara otomatis. Mendukung berbagai format file (PDF, gambar, video, dokumen Office, text) dengan hasil optimal dan kualitas terjaga.

### ✨ Fitur Utama

- 🧠 **AI Auto-Selection** - Pemilihan metode kompresi terbaik secara otomatis
- 📦 **Multi-Format Support** - PDF, gambar (JPEG, PNG, WebP), video (MP4), Office (DOCX, XLSX, PPTX), text
- ⚡ **Batch Processing** - Kompresi banyak file sekaligus
- 🔒 **Sensitive Mode** - Deteksi entitas sensitif untuk dokumen penting
- 🔄 **Differential Compression** - Patch/restore untuk backup dan sync
- 🚀 **Fast & Efficient** - Proses cepat dengan hasil optimal
- 🔐 **Privacy First** - File dihapus otomatis setelah proses
- 🌐 **REST API** - API lengkap untuk integrasi aplikasi lain

### 🎯 Use Cases

- **Web Optimization** - Kompres gambar dan asset untuk website
- **Document Archiving** - Arsip dokumen dengan ukuran minimal
- **Media Management** - Kelola file media besar (video, foto)
- **Backup & Sync** - Differential compression untuk backup efisien
- **Developer Tools** - API untuk integrasi ke aplikasi/pipeline

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+**
- **Node.js 18+** (untuk frontend)
- **FFmpeg** (untuk kompresi video)
- **Ghostscript** (untuk optimasi PDF)

### Installation

#### 1. Clone Repository

```bash
git clone https://github.com/ustadzCoding-dev/smartShrinkAI.git
cd smartShrinkAI
```

#### 2. Setup Backend

```bash
cd backend

# Buat virtual environment
python -m venv env

# Aktifkan virtual environment
# Windows:
env\Scripts\activate
# Linux/Mac:
source env/bin/activate

# Install dependencies
pip install -r requirements.txt

# Jalankan backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Backend akan berjalan di `http://localhost:8000`

#### 3. Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Jalankan development server
npm run dev
```

Frontend akan berjalan di `http://localhost:3000`

### 🎮 Usage

1. Buka browser ke `http://localhost:3000`
2. Upload file yang ingin dikompres (drag & drop atau klik)
3. Pilih metode kompresi (AI Otomatis direkomendasikan)
4. Klik **Mulai Kompresi**
5. Download hasil kompresi

## 📚 Documentation

Dokumentasi lengkap tersedia di folder [`docs/`](docs/):

- **[Getting Started](docs/01-getting-started/)** - Instalasi dan konfigurasi
- **[Architecture](docs/02-architecture/)** - Arsitektur sistem
- **[API Documentation](docs/03-api-documentation/)** - API reference lengkap
- **[Features](docs/04-features/)** - Penjelasan fitur-fitur
- **[User Guide](docs/05-user-guide/)** - Panduan pengguna
- **[Developer Guide](docs/06-developer-guide/)** - Panduan developer
- **[Deployment](docs/07-deployment/)** - Panduan deployment
- **[Integration](docs/08-integration/)** - Integrasi API

## 🏗️ Architecture

```
SmartShrink AI
├── Backend (FastAPI)
│   ├── REST API endpoints
│   ├── Compression engines
│   ├── AI selector
│   └── SQLite database
│
├── Frontend (Next.js)
│   ├── Web interface
│   ├── File upload
│   └── Result display
│
└── Storage
    ├── Uploaded files
    └── Compressed results
```

### Tech Stack

**Backend:**
- FastAPI (Python web framework)
- SQLite (metadata storage)
- Pillow (image processing)
- pikepdf (PDF optimization)
- FFmpeg (video compression)
- Ghostscript (PDF compression)

**Frontend:**
- Next.js 15 (React framework)
- Tailwind CSS (styling)
- Axios (HTTP client)
- React Dropzone (file upload)

## 🔧 API Example

### Upload File

```bash
curl -X POST "http://localhost:8000/upload" \
  -H "x-api-key: demo-key-123" \
  -F "file=@document.pdf"
```

Response:
```json
{
  "file_id": "abc123-def456",
  "filename": "document.pdf",
  "mime_type": "application/pdf"
}
```

### Compress File

```bash
curl -X POST "http://localhost:8000/compress" \
  -H "x-api-key: demo-key-123" \
  -F "file_id=abc123-def456" \
  -F "method=ai"
```

### Download Result

```bash
curl -X GET "http://localhost:8000/download/abc123-def456" \
  -H "x-api-key: demo-key-123" \
  --output compressed.pdf
```

Lihat [API Documentation](docs/03-api-documentation/) untuk detail lengkap.

## 📊 Supported Formats

| Format | Extension | Compression Method | Typical Ratio |
|--------|-----------|-------------------|---------------|
| PDF | `.pdf` | Ghostscript | 30-70% |
| Images | `.jpg`, `.png`, `.webp` | WebP conversion | 40-80% |
| Video | `.mp4` | FFmpeg | 20-50% |
| Office | `.docx`, `.xlsx`, `.pptx` | Image optimization | 10-40% |
| Text | `.txt`, `.csv`, `.json`, `.xml` | Gzip | 60-90% |
| Archives | `.zip`, `.rar`, `.7z` | Skip (already compressed) | - |

## 🔐 Security & Privacy

- ✅ API key authentication
- ✅ Rate limiting (30 req/min)
- ✅ File size validation (max 500MB)
- ✅ CORS protection
- ✅ Auto file cleanup
- ✅ Sensitive mode untuk dokumen penting

## 🛠️ Development

### Run Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### Code Style

```bash
# Python (backend)
black backend/
flake8 backend/

# JavaScript (frontend)
npm run lint
```

### Contributing

Lihat [CONTRIBUTING.md](CONTRIBUTING.md) untuk panduan kontribusi.

## 📈 Roadmap

- [x] MVP dengan kompresi multi-format
- [x] Batch processing
- [x] Web interface modern
- [x] API authentication
- [ ] Machine learning model untuk AI selector
- [ ] Docker containerization
- [ ] Cloud storage integration (S3, GCS)
- [ ] Real-time compression progress
- [ ] User dashboard & analytics
- [ ] Mobile app (React Native)

## 📝 Changelog

Lihat [CHANGELOG.md](CHANGELOG.md) untuk riwayat perubahan.

## 🤝 Contributing

Kontribusi sangat diterima! Silakan:

1. Fork repository ini
2. Buat branch fitur (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

## 📄 License

Project ini dilisensikan di bawah [MIT License](LICENSE).

## 👥 Authors

- **Afrizal Ilza Muadhif** - *Initial work* - [GitHub](https://github.com/ustadzCoding-dev)

## 🙏 Acknowledgments

- FastAPI untuk framework backend yang powerful
- Next.js untuk framework frontend modern
- Pillow, pikepdf, FFmpeg untuk compression engines
- Komunitas open source
---

**Made with ❤️ by Afrizal Ilza Munadhif**

# 🔌 API Endpoints Reference

> **Last Updated**: 2025-11-07  
> **Base URL**: `http://localhost:8000` (development)  
> **API Version**: 1.0.0

Dokumentasi lengkap semua API endpoints SmartShrink AI.

## 📋 Table of Contents

- [Authentication](#authentication)
- [Health Check](#health-check)
- [Upload File](#upload-file)
- [Compress File](#compress-file)
- [Batch Compress](#batch-compress)
- [Get Result](#get-result)
- [Download File](#download-file)
- [Compression Methods](#compression-methods)
- [Differential Compression](#differential-compression)

## 🔐 Authentication

Semua endpoints (kecuali `/health`) memerlukan API key.

**Header Required:**
```
x-api-key: your-api-key-here
```

**Default API Key:** `demo-key-123`

Lihat [Authentication Guide](authentication.md) untuk detail.

---

## 🏥 Health Check

Check status backend server.

### `GET /health`

**No authentication required**

**Response:**
```json
{
  "status": "ok"
}
```

**Example:**
```bash
curl http://localhost:8000/health
```

---

## 📤 Upload File

Upload file untuk dikompresi.

### `POST /upload`

**Headers:**
- `x-api-key`: Your API key
- `Content-Type`: `multipart/form-data`

**Body (form-data):**
- `file`: File to upload (max 500MB)

**Response:**
```json
{
  "file_id": "abc123-def456-ghi789",
  "filename": "document.pdf",
  "mime_type": "application/pdf"
}
```

**Example:**
```bash
curl -X POST "http://localhost:8000/upload" \
  -H "x-api-key: demo-key-123" \
  -F "file=@document.pdf"
```

**Supported Formats:**
- PDF: `.pdf`
- Images: `.jpg`, `.jpeg`, `.png`, `.webp`, `.gif`, `.tiff`, `.bmp`
- Video: `.mp4`
- Office: `.docx`, `.xlsx`, `.pptx`
- Text: `.txt`, `.csv`, `.json`, `.xml`, `.html`
- Archives: `.zip`, `.rar`, `.7z`, `.tar` (no recompression)

**Error Responses:**

| Status Code | Description |
|-------------|-------------|
| 401 | Invalid or missing API key |
| 413 | File too large (>500MB) |
| 415 | Unsupported file type |

---

## 🗜️ Compress File

Compress uploaded file dengan metode tertentu.

### `POST /compress`

**Headers:**
- `x-api-key`: Your API key
- `Content-Type`: `multipart/form-data`

**Body (form-data):**
- `file_id` (required): File ID from upload
- `method` (required): Compression method
  - `ai` - AI auto-selection ⭐ Recommended
  - `pdf_optimize` - Ghostscript for PDF
  - `gzip` - Gzip compression
  - `brotli` - Brotli compression
  - `webp` - WebP for images
- `sensitive_mode` (optional): `true` or `false` (default: `false`)
- `profile` (optional): `default`, `web`, `archive`, `network` (default: `default`)

**Response:**
```json
{
  "status": "ok",
  "file_id": "abc123-def456-ghi789",
  "original_filename": "document.pdf",
  "compressed_filename": "compressed_abc123_document.pdf",
  "mime_type": "application/pdf",
  "size_before": 5242880,
  "size_after": 1835008,
  "compression_method": "gs",
  "ratio": 0.35,
  "elapsed": 2.456
}
```

**Example:**
```bash
curl -X POST "http://localhost:8000/compress" \
  -H "x-api-key: demo-key-123" \
  -F "file_id=abc123-def456-ghi789" \
  -F "method=ai"
```

**With Sensitive Mode:**
```bash
curl -X POST "http://localhost:8000/compress" \
  -H "x-api-key: demo-key-123" \
  -F "file_id=abc123-def456-ghi789" \
  -F "method=ai" \
  -F "sensitive_mode=true"
```

**Error Responses:**

| Status Code | Description |
|-------------|-------------|
| 404 | File ID not found |
| 415 | Unsupported file type for compression |
| 429 | Rate limit exceeded (30 req/min) |
| 500 | Compression failed |
| 501 | Compression method not implemented |

---

## 📦 Batch Compress

Compress multiple files sekaligus.

### `POST /batch_compress`

**Headers:**
- `x-api-key`: Your API key
- `Content-Type`: `application/json`

**Body (JSON):**
```json
{
  "items": [
    {
      "file_id": "abc123",
      "method": "ai",
      "sensitive_mode": false,
      "profile": "default"
    },
    {
      "file_id": "def456",
      "method": "webp"
    }
  ]
}
```

**Response:**
```json
[
  {
    "file_id": "abc123",
    "result": {
      "file_id": "abc123",
      "original_filename": "photo1.jpg",
      "compressed_filename": "compressed_abc123_photo1.webp",
      "size_before": 3145728,
      "size_after": 921600,
      "compression_method": "webp",
      "ratio": 0.293
    }
  },
  {
    "file_id": "def456",
    "result": {
      "file_id": "def456",
      "original_filename": "photo2.jpg",
      "compressed_filename": "compressed_def456_photo2.webp",
      "size_before": 2621440,
      "size_after": 786432,
      "compression_method": "webp",
      "ratio": 0.3
    }
  }
]
```

**Example:**
```bash
curl -X POST "http://localhost:8000/batch_compress" \
  -H "x-api-key: demo-key-123" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {"file_id": "abc123", "method": "ai"},
      {"file_id": "def456", "method": "ai"}
    ]
  }'
```

---

## 📊 Get Result

Get compression result dan statistik.

### `GET /result/{file_id}`

**Headers:**
- `x-api-key`: Your API key

**Path Parameters:**
- `file_id`: File ID from upload

**Response (Success):**
```json
{
  "id": "abc123-def456-ghi789",
  "original_filename": "document.pdf",
  "compressed_filename": "compressed_abc123_document.pdf",
  "mime_type": "application/pdf",
  "size_before": 5242880,
  "size_after": 1835008,
  "compression_method": "gs",
  "ratio": 0.35,
  "elapsed": 2.456,
  "download_url": "/download/abc123-def456-ghi789"
}
```

**Response (Pending):**
```json
{
  "status": "pending"
}
```
Status Code: `202 Accepted`

**Example:**
```bash
curl -X GET "http://localhost:8000/result/abc123-def456-ghi789" \
  -H "x-api-key: demo-key-123"
```

**Error Responses:**

| Status Code | Description |
|-------------|-------------|
| 404 | File ID not found |
| 202 | Compression still in progress |

---

## 📥 Download File

Download file (original atau compressed).

### `GET /download/{file_id}`

**Headers:**
- `x-api-key`: Your API key

**Path Parameters:**
- `file_id`: File ID from upload

**Query Parameters:**
- `mode` (optional): `compressed` (default) or `original`

**Response:**
File binary dengan appropriate headers.

**Example (Download Compressed):**
```bash
curl -X GET "http://localhost:8000/download/abc123-def456-ghi789" \
  -H "x-api-key: demo-key-123" \
  --output compressed_file.pdf
```

**Example (Download Original):**
```bash
curl -X GET "http://localhost:8000/download/abc123-def456-ghi789?mode=original" \
  -H "x-api-key: demo-key-123" \
  --output original_file.pdf
```

**Error Responses:**

| Status Code | Description |
|-------------|-------------|
| 404 | File not found or not compressed yet |

---

## 📋 Compression Methods

Get list of available compression methods.

### `GET /compression_methods`

**No authentication required**

**Response:**
```json
[
  {
    "value": "ai",
    "label": "AI (Otomatis)",
    "desc": "Pilih metode kompresi terbaik secara otomatis dengan analisis cerdas."
  },
  {
    "value": "gzip",
    "label": "Gzip (Text/PDF)",
    "desc": "Kompresi lossless umum, sangat efektif untuk file teks dan PDF sederhana."
  },
  {
    "value": "brotli",
    "label": "Brotli (Universal)",
    "desc": "Kompresi lossless modern, cocok untuk berbagai tipe file."
  },
  {
    "value": "webp",
    "label": "WebP (Gambar)",
    "desc": "Kompresi gambar ke format WebP, sangat efektif untuk JPEG/PNG."
  },
  {
    "value": "pdf_optimize",
    "label": "PDF Optimizer (PDF)",
    "desc": "Optimasi khusus PDF, mengurangi ukuran dengan kompresi konten internal."
  }
]
```

**Example:**
```bash
curl http://localhost:8000/compression_methods
```

---

## 🔄 Differential Compression

Create patch atau restore file dari patch (advanced feature).

### `POST /diff_compress`

**Headers:**
- `x-api-key`: Your API key
- `Content-Type`: `multipart/form-data`

**Body (form-data) - Create Patch:**
- `file_id`: New file ID
- `base_file_id`: Base/old file ID
- `method`: `patch`

**Body (form-data) - Restore from Patch:**
- `base_file_id`: Base file ID
- `patch_file_id`: Patch file ID
- `method`: `restore`

**Response (Patch):**
```json
{
  "patch_file": "patch_base123_new456",
  "patch_path": "/path/to/patch_file"
}
```

**Response (Restore):**
```json
{
  "restored_file": "restored_base123_patch789",
  "restored_path": "/path/to/restored_file"
}
```

**Example (Create Patch):**
```bash
curl -X POST "http://localhost:8000/diff_compress" \
  -H "x-api-key: demo-key-123" \
  -F "file_id=new456" \
  -F "base_file_id=base123" \
  -F "method=patch"
```

**Example (Restore):**
```bash
curl -X POST "http://localhost:8000/diff_compress" \
  -H "x-api-key: demo-key-123" \
  -F "base_file_id=base123" \
  -F "patch_file_id=patch789" \
  -F "method=restore"
```

---

## 📊 Rate Limiting

All endpoints (except `/health` and `/compression_methods`) are rate limited:

- **Limit**: 30 requests per minute per IP
- **Header**: `X-RateLimit-Limit`, `X-RateLimit-Remaining`
- **Error**: `429 Too Many Requests`

**Response when rate limited:**
```
Rate limit exceeded
```

---

## 🔗 Quick Reference

| Endpoint | Method | Auth | Rate Limit | Description |
|----------|--------|------|------------|-------------|
| `/health` | GET | ❌ | ❌ | Health check |
| `/upload` | POST | ✅ | ✅ | Upload file |
| `/compress` | POST | ✅ | ✅ | Compress file |
| `/batch_compress` | POST | ✅ | ✅ | Batch compress |
| `/result/{file_id}` | GET | ✅ | ✅ | Get result |
| `/download/{file_id}` | GET | ✅ | ✅ | Download file |
| `/compression_methods` | GET | ❌ | ❌ | List methods |
| `/diff_compress` | POST | ✅ | ✅ | Diff compression |

---

## 📚 See Also

- [Authentication](authentication.md) - API key setup
- [Error Codes](error-codes.md) - Error handling
- [Rate Limiting](rate-limiting.md) - Rate limit details
- [Integration Examples](../08-integration/) - Code examples

---

**Previous**: [← API Overview](overview.md) | **Next**: [Authentication →](authentication.md)

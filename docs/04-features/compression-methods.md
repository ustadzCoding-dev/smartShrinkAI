# 🗜️ Compression Methods

> **Last Updated**: 2025-11-07

SmartShrink AI mendukung berbagai metode kompresi yang dioptimalkan untuk tipe file berbeda.

## 📋 Available Methods

### 1. 🤖 AI (Otomatis) ⭐ **Recommended**

**Value**: `ai`

AI selector secara otomatis memilih metode kompresi terbaik berdasarkan:
- Tipe file (MIME type)
- Ukuran file
- Nama file & ekstensi
- Profile kompresi (web, archive, network)

**Best For**: Semua tipe file

**How It Works**:
```python
# Backend logic (simplified)
if mime_type == "application/pdf":
    return "pdf_optimize"  # Ghostscript
elif mime_type.startswith("image/"):
    return "webp"
elif mime_type.startswith("text/"):
    return "gzip"
elif file_extension in [".docx", ".xlsx", ".pptx"]:
    return "office_optimize"
else:
    return "brotli"
```

**Example**:
```bash
curl -X POST "http://localhost:8000/compress" \
  -H "x-api-key: demo-key-123" \
  -F "file_id=abc123" \
  -F "method=ai"
```

---

### 2. 📄 Ghostscript (PDF)

**Value**: `pdf_optimize`

Optimasi khusus untuk file PDF menggunakan Ghostscript.

**Features**:
- Kompresi gambar dalam PDF
- Downsampling images
- Font subsetting
- Remove metadata (optional)

**Best For**: 
- PDF documents
- PDF dengan banyak gambar
- Scanned PDFs

**Compression Ratio**: 30-70%

**Example**:
```bash
curl -X POST "http://localhost:8000/compress" \
  -H "x-api-key: demo-key-123" \
  -F "file_id=abc123" \
  -F "method=pdf_optimize"
```

**Requirements**: Ghostscript harus terinstall

---

### 3. 🗜️ Gzip

**Value**: `gzip`

Kompresi lossless standar, sangat efektif untuk text-based files.

**Best For**:
- Text files (`.txt`)
- CSV files (`.csv`)
- JSON files (`.json`)
- XML files (`.xml`)
- HTML files (`.html`)
- Log files

**Compression Ratio**: 60-90% untuk text files

**Pros**:
- ✅ Lossless
- ✅ Fast
- ✅ Universal support
- ✅ Excellent for text

**Cons**:
- ❌ Not optimal for binary files
- ❌ Lower ratio for already compressed files

**Example**:
```bash
curl -X POST "http://localhost:8000/compress" \
  -H "x-api-key: demo-key-123" \
  -F "file_id=abc123" \
  -F "method=gzip"
```

---

### 4. ⚡ Brotli

**Value**: `brotli`

Kompresi modern dari Google, lebih efisien dari Gzip.

**Best For**:
- Web assets
- JavaScript/CSS files
- Binary files
- Universal fallback

**Compression Ratio**: 15-30% better than Gzip

**Pros**:
- ✅ Lossless
- ✅ Better ratio than Gzip
- ✅ Good for web delivery
- ✅ Works on any file type

**Cons**:
- ❌ Slower than Gzip
- ❌ Less universal support

**Example**:
```bash
curl -X POST "http://localhost:8000/compress" \
  -H "x-api-key: demo-key-123" \
  -F "file_id=abc123" \
  -F "method=brotli"
```

---

### 5. 🖼️ WebP

**Value**: `webp`

Konversi gambar ke format WebP (Google).

**Best For**:
- JPEG images
- PNG images
- Web images
- Photo galleries

**Compression Ratio**: 40-80% vs JPEG/PNG

**Pros**:
- ✅ Excellent compression
- ✅ Supports transparency (like PNG)
- ✅ Supports animation (like GIF)
- ✅ Modern browser support

**Cons**:
- ❌ Lossy by default (quality=80)
- ❌ Not all software supports WebP
- ❌ Changes file format

**Example**:
```bash
curl -X POST "http://localhost:8000/compress" \
  -H "x-api-key: demo-key-123" \
  -F "file_id=abc123" \
  -F "method=webp"
```

---

## 📊 Comparison Table

| Method | Type | Speed | Ratio | Lossless | Best For |
|--------|------|-------|-------|----------|----------|
| **AI** | Auto | Varies | Best | Varies | Everything ⭐ |
| **Ghostscript** | PDF | Medium | High | Yes* | PDF documents |
| **Gzip** | Generic | Fast | High | Yes | Text files |
| **Brotli** | Generic | Medium | Very High | Yes | Web assets |
| **WebP** | Image | Fast | Very High | No | Images |

*Ghostscript can be lossy or lossless depending on settings

---

## 🎯 Method Selection Guide

### By File Type

| File Type | Recommended Method | Alternative |
|-----------|-------------------|-------------|
| PDF | AI / Ghostscript | Gzip |
| JPEG/PNG | AI / WebP | - |
| MP4 Video | AI (FFmpeg) | - |
| DOCX/XLSX/PPTX | AI (Office Optimize) | Brotli |
| TXT/CSV/JSON | AI / Gzip | Brotli |
| ZIP/RAR/7z | Skip (already compressed) | - |

### By Use Case

**Web Optimization**:
- Images → WebP
- Text/CSS/JS → Brotli
- PDF → Ghostscript

**Document Archiving**:
- PDF → Ghostscript
- Office → AI (Office Optimize)
- Text → Gzip

**Backup & Sync**:
- Use Differential Compression
- Method: AI for each file type

**Maximum Compression**:
- Try all methods, keep best result
- Or use AI selector

---

## 🔧 Advanced Options

### Compression Profiles

Available when using `method=ai`:

**1. Default Profile**
```bash
-F "profile=default"
```
Balanced compression for general use.

**2. Web Profile**
```bash
-F "profile=web"
```
Optimized for web delivery:
- Images → WebP
- Text → Brotli
- Focus on load speed

**3. Archive Profile**
```bash
-F "profile=archive"
```
Maximum compression for long-term storage:
- Higher compression levels
- Slower but better ratio

**4. Network Profile**
```bash
-F "profile=network"
```
Optimized for network transfer:
- Fast compression
- Good ratio
- Low CPU usage

### Sensitive Mode

For sensitive documents:
```bash
-F "sensitive_mode=true"
```

Features:
- Lossless compression only
- NLP entity detection (PII, emails, etc.)
- Metadata in result
- Extra validation

---

## 🧪 Testing Methods

### Test All Methods

```python
import requests

file_id = "abc123"
methods = ["ai", "gzip", "brotli", "webp", "pdf_optimize"]

results = {}
for method in methods:
    try:
        response = requests.post(
            "http://localhost:8000/compress",
            headers={"x-api-key": "demo-key-123"},
            data={"file_id": file_id, "method": method}
        )
        results[method] = response.json()
    except:
        results[method] = None

# Find best method
best_method = min(results, key=lambda m: results[m]["size_after"] if results[m] else float('inf'))
print(f"Best method: {best_method}")
```

---

## 📚 See Also

- [AI Selector](ai-selector.md) - How AI chooses methods
- [Supported Formats](supported-formats.md) - File format details
- [API Documentation](../03-api-documentation/compress.md) - Compress endpoint

---

**Previous**: [← Features Overview](README.md) | **Next**: [AI Selector →](ai-selector.md)

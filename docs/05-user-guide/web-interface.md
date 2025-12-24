# 🌐 Web Interface Guide

> **Last Updated**: 2025-11-07

Panduan lengkap menggunakan web interface SmartShrink AI.

## 🚀 Accessing the Interface

1. Pastikan backend dan frontend sudah running
2. Buka browser
3. Navigate ke `http://localhost:3000`

## 🎨 Interface Overview

### Main Page Layout

```
┌─────────────────────────────────────────────┐
│  🤖 SmartShrink AI                    [Nav] │
├─────────────────────────────────────────────┤
│                                             │
│     Think Smart, Shrink Smarter            │
│     (Animated typing text)                 │
│                                             │
│  ┌───────────────────────────────────────┐ │
│  │  📁 Drag & Drop Files Here           │ │
│  │     or click to browse                │ │
│  │                                       │ │
│  │  [Choose Compression Method ▼]       │ │
│  │   • AI (Otomatis) ⭐                 │ │
│  │   • Ghostscript (PDF)                │ │
│  │   • Gzip                             │ │
│  │   • Brotli                           │ │
│  │   • WebP                             │ │
│  └───────────────────────────────────────┘ │
│                                             │
│  [Mulai Kompresi] (button)                 │
│                                             │
│  📊 Results (if any)                       │
│                                             │
├─────────────────────────────────────────────┤
│  Why Choose SmartShrink AI?                │
│  [Feature Cards]                           │
├─────────────────────────────────────────────┤
│  Footer                                    │
└─────────────────────────────────────────────┘
```

## 📤 Uploading Files

### Method 1: Drag & Drop

1. **Drag** file dari file explorer
2. **Drop** ke area upload (highlight biru saat hover)
3. File otomatis terupload
4. Muncul di daftar file

### Method 2: Click to Browse

1. **Klik** area upload
2. File picker akan terbuka
3. **Pilih** file (bisa multiple)
4. Klik **Open**
5. File otomatis terupload

### Supported Files

✅ **Supported**:
- PDF (`.pdf`)
- Images (`.jpg`, `.jpeg`, `.png`, `.webp`, `.gif`, `.tiff`, `.bmp`)
- Video (`.mp4`)
- Office (`.docx`, `.xlsx`, `.pptx`)
- Text (`.txt`, `.csv`, `.json`, `.xml`, `.html`)

❌ **Not Supported**:
- Executable files (`.exe`, `.dll`)
- System files
- Encrypted files

### File Size Limit

- **Maximum**: 500 MB per file
- **Recommended**: < 100 MB for best performance

### Multiple Files

- ✅ Upload multiple files sekaligus
- ✅ Batch compression supported
- ⚠️ Total size tidak boleh > 2 GB

## 🗜️ Choosing Compression Method

### Dropdown Menu

Klik dropdown untuk melihat metode tersedia:

**1. 🤖 AI (Otomatis)** ⭐ *Recommended*
- Otomatis pilih metode terbaik
- Cocok untuk semua file
- Default selection

**2. 📄 Ghostscript (PDF)**
- Khusus untuk PDF
- Optimasi gambar dalam PDF
- Requires Ghostscript installed

**3. 🗜️ Gzip**
- Untuk text files
- Fast & efficient
- Lossless

**4. ⚡ Brotli**
- Universal compression
- Better than Gzip
- Lossless

**5. 🖼️ WebP**
- Untuk gambar
- Convert to WebP format
- Lossy (quality 80%)

### Recommendation

**For beginners**: Always use **AI (Otomatis)**

**For advanced users**:
- PDF documents → Ghostscript
- Photos → WebP
- Text/JSON → Gzip
- Mixed files → AI

## 🚀 Starting Compression

### Single File

1. Upload file
2. Choose method
3. Click **"Mulai Kompresi"**
4. Wait for progress bar
5. Download result

### Multiple Files (Batch)

1. Upload multiple files
2. All files akan muncul di list
3. Choose method (applies to all)
4. Click **"Mulai Kompresi"**
5. Progress bar untuk batch
6. Results muncul satu per satu

### Progress Indicators

**Uploading**:
```
⏳ Mengunggah file...
[=========>        ] 45%
```

**Compressing**:
```
🗜️ Memproses...
[===============>  ] 75%
```

**Complete**:
```
✅ Kompresi selesai!
```

## 📊 Viewing Results

### Result Card

Setelah kompresi selesai, muncul card dengan info:

```
┌─────────────────────────────────────────┐
│ 📄 document.pdf                         │
│                                         │
│ Ukuran Sebelum:    5.2 MB              │
│ Ukuran Sesudah:    1.8 MB              │
│ Rasio Kompresi:    34.6%               │
│ Metode:            Ghostscript          │
│                                         │
│ [Unduh] (button)                       │
└─────────────────────────────────────────┘
```

### Understanding Metrics

**Ukuran Sebelum**: Original file size

**Ukuran Sesudah**: Compressed file size

**Rasio Kompresi**: 
- Lower = better compression
- 34.6% = file now 34.6% of original size
- Saved: 65.4% of space

**Metode**: 
- Actual method used
- May differ from selected if AI chose different

## 📥 Downloading Results

### Single Download

1. Klik tombol **"Unduh"** pada result card
2. Browser akan download file
3. File tersimpan di folder Downloads
4. Filename: `compressed_[original_name]`

### Batch Download

- Download satu per satu
- Klik **"Unduh"** pada setiap result card
- Atau gunakan browser download manager

### Download Tips

✅ **Best Practices**:
- Check file size before download
- Verify compression ratio
- Test file after download

⚠️ **Notes**:
- Download link valid selama session
- File auto-deleted after 24 hours
- Re-compress if link expired

## ⚠️ Error Handling

### Common Errors

**1. Upload Failed**
```
❌ Terjadi error saat upload
```
**Solutions**:
- Check file size (< 500MB)
- Check file format (supported?)
- Check internet connection
- Try again

**2. Compression Failed**
```
❌ Kompresi gagal
```
**Solutions**:
- For PDF: Install Ghostscript
- For Video: Install FFmpeg
- Try different method
- Check backend logs

**3. Download Failed**
```
❌ Gagal mengunduh file
```
**Solutions**:
- Check internet connection
- File may be expired
- Re-compress file
- Contact support

### Error Messages

| Message | Meaning | Solution |
|---------|---------|----------|
| File too large | > 500MB | Split file or compress locally first |
| Unsupported format | Format not supported | Convert to supported format |
| Rate limit exceeded | Too many requests | Wait 1 minute |
| Server error | Backend issue | Check backend status |

## 🎨 UI Features

### Animations

**Typing Text**:
- "Think Smart, Shrink Smarter"
- Loops continuously
- Smooth typing effect

**Progress Bar**:
- Smooth animation
- Real-time updates
- Color changes (blue → green)

**Result Cards**:
- Fade-in animation
- Hover effects
- Gradient backgrounds

### Responsive Design

**Desktop** (> 1024px):
- Full layout
- Side-by-side cards
- Large upload area

**Tablet** (768px - 1024px):
- Stacked layout
- Medium upload area
- 2-column cards

**Mobile** (< 768px):
- Single column
- Compact upload area
- Full-width cards

### Dark Mode

Currently not available. Planned for future release.

## 🔧 Advanced Features

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+U` | Open file picker |
| `Ctrl+Enter` | Start compression |
| `Esc` | Cancel upload |

### Browser Compatibility

✅ **Fully Supported**:
- Chrome 90+
- Firefox 88+
- Edge 90+
- Safari 14+

⚠️ **Partial Support**:
- IE 11 (not recommended)
- Older browsers

### Performance Tips

**For Best Performance**:
- Use modern browser
- Close unnecessary tabs
- Stable internet connection
- Don't upload too many files at once (< 10)

## 🐛 Troubleshooting

### UI Not Loading

1. Check backend is running (`http://localhost:8000/health`)
2. Check frontend is running (`http://localhost:3000`)
3. Clear browser cache
4. Try incognito mode
5. Check browser console for errors

### Styling Issues

1. Hard refresh: `Ctrl+Shift+R`
2. Clear cache
3. Check Tailwind CSS loaded
4. Check browser DevTools

### Upload Not Working

1. Check file size
2. Check file format
3. Check API key in console
4. Check CORS settings
5. Check backend logs
---

**Previous**: [← User Guide](README.md) | **Next**: [Upload Files →](upload-files.md)

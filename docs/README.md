# 📚 SmartShrink AI Documentation

Selamat datang di dokumentasi lengkap **SmartShrink AI**!

## 📖 Table of Contents

### 1️⃣ [Getting Started](01-getting-started/)
Panduan untuk memulai menggunakan SmartShrink AI
- [Installation](01-getting-started/installation.md) - Instalasi dan setup
- [Quick Start](01-getting-started/quick-start.md) - Mulai cepat dalam 5 menit
- [Configuration](01-getting-started/configuration.md) - Konfigurasi environment
- [Troubleshooting](01-getting-started/troubleshooting.md) - Solusi masalah umum

### 2️⃣ [Architecture](02-architecture/)
Memahami arsitektur sistem SmartShrink AI
- [Overview](02-architecture/overview.md) - Gambaran umum arsitektur
- [Backend Structure](02-architecture/backend-structure.md) - Struktur backend
- [Frontend Structure](02-architecture/frontend-structure.md) - Struktur frontend
- [Database Schema](02-architecture/database-schema.md) - Schema database SQLite
- [Data Flow](02-architecture/data-flow.md) - Alur data dalam sistem

### 3️⃣ [API Documentation](03-api-documentation/)
Referensi lengkap REST API
- [Overview](03-api-documentation/overview.md) - Pengenalan API
- [Authentication](03-api-documentation/authentication.md) - API key & autentikasi
- [Endpoints](03-api-documentation/endpoints.md) - Daftar semua endpoints
- [Upload](03-api-documentation/upload.md) - POST /upload
- [Compress](03-api-documentation/compress.md) - POST /compress
- [Batch Compress](03-api-documentation/batch-compress.md) - POST /batch_compress
- [Result](03-api-documentation/result.md) - GET /result/{file_id}
- [Download](03-api-documentation/download.md) - GET /download/{file_id}
- [Diff Compress](03-api-documentation/diff-compress.md) - POST /diff_compress
- [Compression Methods](03-api-documentation/compression-methods.md) - GET /compression_methods
- [Error Codes](03-api-documentation/error-codes.md) - Error handling
- [Rate Limiting](03-api-documentation/rate-limiting.md) - Rate limit policy

### 4️⃣ [Features](04-features/)
Penjelasan detail fitur-fitur
- [Compression Methods](04-features/compression-methods.md) - Metode kompresi tersedia
- [AI Selector](04-features/ai-selector.md) - Auto-selection dengan AI
- [Sensitive Mode](04-features/sensitive-mode.md) - Mode untuk dokumen sensitif
- [Batch Processing](04-features/batch-processing.md) - Kompresi batch
- [Differential Compression](04-features/differential-compression.md) - Diff/patch
- [Supported Formats](04-features/supported-formats.md) - Format file support
- [File Size Limits](04-features/file-size-limits.md) - Batasan ukuran file

### 5️⃣ [User Guide](05-user-guide/)
Panduan pengguna web interface
- [Web Interface](05-user-guide/web-interface.md) - Navigasi UI web
- [Upload Files](05-user-guide/upload-files.md) - Cara upload file
- [Choose Method](05-user-guide/choose-method.md) - Memilih metode kompresi
- [Download Results](05-user-guide/download-results.md) - Download hasil
- [Best Practices](05-user-guide/best-practices.md) - Tips & best practices

### 6️⃣ [Developer Guide](06-developer-guide/)
Panduan untuk developer
- [Setup Development](06-developer-guide/setup-development.md) - Setup dev environment
- [Backend Development](06-developer-guide/backend-development.md) - Develop backend
- [Frontend Development](06-developer-guide/frontend-development.md) - Develop frontend
- [Adding Compression](06-developer-guide/adding-compression.md) - Tambah metode baru
- [Testing](06-developer-guide/testing.md) - Testing guide
- [Code Style](06-developer-guide/code-style.md) - Code conventions
- [Debugging](06-developer-guide/debugging.md) - Debugging tips

### 7️⃣ [Deployment](07-deployment/)
Panduan deployment ke production
- [Local Deployment](07-deployment/local-deployment.md) - Deploy lokal
- [Production Deployment](07-deployment/production-deployment.md) - Deploy production
- [Docker](07-deployment/docker.md) - Docker setup
- [Vercel Deployment](07-deployment/vercel-deployment.md) - Deploy frontend ke Vercel
- [Backend Hosting](07-deployment/backend-hosting.md) - Options hosting backend
- [Environment Variables](07-deployment/environment-variables.md) - Setup env vars
- [Monitoring](07-deployment/monitoring.md) - Monitoring & logging

### 8️⃣ [Integration](08-integration/)
Integrasi dengan aplikasi lain
- [API Integration](08-integration/api-integration.md) - Cara integrasi API
- [Python Client](08-integration/python-client.md) - Contoh Python client
- [JavaScript Client](08-integration/javascript-client.md) - Contoh JS client
- [cURL Examples](08-integration/curl-examples.md) - Contoh cURL
- [Postman Collection](08-integration/postman-collection.md) - Setup Postman

### 9️⃣ [Performance](09-performance/)
Optimasi dan performance
- [Benchmarks](09-performance/benchmarks.md) - Performance benchmarks
- [Optimization](09-performance/optimization.md) - Tips optimasi
- [Scaling](09-performance/scaling.md) - Strategi scaling

### 🔟 [Security](10-security/)
Keamanan dan privacy
- [Security Overview](10-security/security-overview.md) - Praktik keamanan
- [API Key Management](10-security/api-key-management.md) - Kelola API keys
- [File Validation](10-security/file-validation.md) - Validasi file
- [Data Privacy](10-security/data-privacy.md) - Kebijakan privacy

### 1️⃣1️⃣ [Maintenance](11-maintenance/)
Maintenance dan operasional
- [Backup & Restore](11-maintenance/backup-restore.md) - Backup & restore
- [Database Maintenance](11-maintenance/database-maintenance.md) - Maintenance DB
- [Cleanup Storage](11-maintenance/cleanup-storage.md) - Cleanup storage
- [Updates](11-maintenance/updates.md) - Update procedures

### 1️⃣2️⃣ [Appendix](12-appendix/)
Referensi tambahan
- [Glossary](12-appendix/glossary.md) - Istilah teknis
- [FAQ](12-appendix/faq.md) - Frequently Asked Questions
- [Resources](12-appendix/resources.md) - External resources
- [Roadmap](12-appendix/roadmap.md) - Future roadmap

## 🚀 Quick Links

- **[Installation Guide](01-getting-started/installation.md)** - Mulai instalasi
- **[API Reference](03-api-documentation/endpoints.md)** - API documentation
- **[Examples](../examples/)** - Code examples
- **[GitHub Issues](https://github.com/ustadzCoding-dev/smartShrinkAI/issues)** - Report bugs

## 📝 Contributing to Documentation

Dokumentasi ini adalah living document. Jika Anda menemukan kesalahan atau ingin menambahkan informasi:

1. Fork repository
2. Edit file markdown yang relevan
3. Submit pull request
---

**Last Updated**: 2025-11-07  
**Version**: 1.0.0

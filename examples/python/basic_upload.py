#!/usr/bin/env python3
"""
SmartShrink AI - Basic Upload Example

Contoh sederhana upload dan kompresi file menggunakan Python.
"""

import requests
import sys
from pathlib import Path

# Configuration
API_BASE = "http://localhost:8000"
API_KEY = "demo-key-123"

def upload_file(file_path: str) -> dict:
    """
    Upload file ke SmartShrink AI.
    
    Args:
        file_path: Path ke file yang akan diupload
        
    Returns:
        dict: Response dengan file_id, filename, mime_type
    """
    url = f"{API_BASE}/upload"
    headers = {"x-api-key": API_KEY}
    
    with open(file_path, "rb") as f:
        files = {"file": f}
        response = requests.post(url, headers=headers, files=files)
    
    response.raise_for_status()
    return response.json()

def compress_file(file_id: str, method: str = "ai") -> dict:
    """
    Kompres file yang sudah diupload.
    
    Args:
        file_id: File ID dari hasil upload
        method: Metode kompresi (ai, gzip, brotli, webp, pdf_optimize)
        
    Returns:
        dict: Response dengan hasil kompresi
    """
    url = f"{API_BASE}/compress"
    headers = {"x-api-key": API_KEY}
    data = {
        "file_id": file_id,
        "method": method
    }
    
    response = requests.post(url, headers=headers, data=data)
    response.raise_for_status()
    return response.json()

def download_file(file_id: str, output_path: str, mode: str = "compressed"):
    """
    Download file hasil kompresi.
    
    Args:
        file_id: File ID
        output_path: Path untuk menyimpan file
        mode: 'compressed' atau 'original'
    """
    url = f"{API_BASE}/download/{file_id}"
    headers = {"x-api-key": API_KEY}
    params = {"mode": mode}
    
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    
    with open(output_path, "wb") as f:
        f.write(response.content)

def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: python basic_upload.py <file_path>")
        print("Example: python basic_upload.py document.pdf")
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    if not Path(file_path).exists():
        print(f"Error: File '{file_path}' not found")
        sys.exit(1)
    
    print(f"📤 Uploading: {file_path}")
    
    try:
        # Step 1: Upload
        upload_result = upload_file(file_path)
        file_id = upload_result["file_id"]
        filename = upload_result["filename"]
        print(f"✅ Upload success! File ID: {file_id}")
        
        # Step 2: Compress
        print(f"🗜️  Compressing with AI method...")
        compress_result = compress_file(file_id, method="ai")
        
        size_before = compress_result["size_before"]
        size_after = compress_result["size_after"]
        ratio = compress_result["ratio"]
        method_used = compress_result["compression_method"]
        
        print(f"✅ Compression complete!")
        print(f"   Method: {method_used}")
        print(f"   Size before: {size_before:,} bytes ({size_before/1024/1024:.2f} MB)")
        print(f"   Size after: {size_after:,} bytes ({size_after/1024/1024:.2f} MB)")
        print(f"   Ratio: {ratio*100:.1f}%")
        print(f"   Saved: {(size_before-size_after)/1024/1024:.2f} MB")
        
        # Step 3: Download
        output_filename = f"compressed_{filename}"
        print(f"📥 Downloading: {output_filename}")
        download_file(file_id, output_filename)
        print(f"✅ Downloaded to: {output_filename}")
        
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
        print(f"   Response: {e.response.text}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

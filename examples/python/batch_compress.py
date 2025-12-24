#!/usr/bin/env python3
"""
SmartShrink AI - Batch Compression Example

Contoh kompresi banyak file sekaligus menggunakan Python.
"""

import requests
import sys
import time
from pathlib import Path
from typing import List, Dict

# Configuration
API_BASE = "http://localhost:8000"
API_KEY = "demo-key-123"

def upload_file(file_path: str) -> dict:
    """Upload single file."""
    url = f"{API_BASE}/upload"
    headers = {"x-api-key": API_KEY}
    
    with open(file_path, "rb") as f:
        files = {"file": f}
        response = requests.post(url, headers=headers, files=files)
    
    response.raise_for_status()
    return response.json()

def batch_compress(file_ids: List[str], method: str = "ai") -> List[dict]:
    """
    Kompres banyak file sekaligus.
    
    Args:
        file_ids: List of file IDs
        method: Compression method
        
    Returns:
        List of compression results
    """
    url = f"{API_BASE}/batch_compress"
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }
    data = {
        "items": [{"file_id": fid, "method": method} for fid in file_ids]
    }
    
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()

def get_result(file_id: str, max_retries: int = 20) -> dict:
    """
    Get compression result dengan polling.
    
    Args:
        file_id: File ID
        max_retries: Maximum polling attempts
        
    Returns:
        dict: Compression result
    """
    url = f"{API_BASE}/result/{file_id}"
    headers = {"x-api-key": API_KEY}
    
    for i in range(max_retries):
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 202:
            # Still processing
            time.sleep(1)
            continue
        else:
            response.raise_for_status()
    
    raise TimeoutError(f"Compression timeout for file_id: {file_id}")

def download_file(file_id: str, output_path: str):
    """Download compressed file."""
    url = f"{API_BASE}/download/{file_id}"
    headers = {"x-api-key": API_KEY}
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    with open(output_path, "wb") as f:
        f.write(response.content)

def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: python batch_compress.py <file1> <file2> ...")
        print("Example: python batch_compress.py doc1.pdf doc2.pdf image.jpg")
        sys.exit(1)
    
    file_paths = sys.argv[1:]
    
    # Validate files
    for path in file_paths:
        if not Path(path).exists():
            print(f"Error: File '{path}' not found")
            sys.exit(1)
    
    print(f"📦 Batch Compression - {len(file_paths)} files")
    print("=" * 60)
    
    try:
        # Step 1: Upload all files
        print("\n📤 Uploading files...")
        uploaded_files = []
        
        for i, file_path in enumerate(file_paths, 1):
            print(f"   [{i}/{len(file_paths)}] Uploading: {Path(file_path).name}")
            result = upload_file(file_path)
            uploaded_files.append({
                "file_id": result["file_id"],
                "filename": result["filename"],
                "path": file_path
            })
        
        print(f"✅ All files uploaded!")
        
        # Step 2: Batch compress
        print("\n🗜️  Starting batch compression...")
        file_ids = [f["file_id"] for f in uploaded_files]
        batch_compress(file_ids, method="ai")
        
        # Step 3: Poll results
        print("\n⏳ Waiting for compression to complete...")
        results = []
        
        for i, file_info in enumerate(uploaded_files, 1):
            file_id = file_info["file_id"]
            filename = file_info["filename"]
            
            print(f"   [{i}/{len(uploaded_files)}] Processing: {filename}")
            result = get_result(file_id)
            results.append({**file_info, **result})
        
        print(f"✅ All compressions complete!")
        
        # Step 4: Display results
        print("\n📊 Compression Results:")
        print("=" * 60)
        
        total_before = 0
        total_after = 0
        
        for i, result in enumerate(results, 1):
            size_before = result["size_before"]
            size_after = result["size_after"]
            ratio = result["ratio"]
            method = result["compression_method"]
            
            total_before += size_before
            total_after += size_after
            
            print(f"\n{i}. {result['filename']}")
            print(f"   Method: {method}")
            print(f"   Before: {size_before/1024/1024:.2f} MB")
            print(f"   After:  {size_after/1024/1024:.2f} MB")
            print(f"   Ratio:  {ratio*100:.1f}%")
            print(f"   Saved:  {(size_before-size_after)/1024/1024:.2f} MB")
        
        # Summary
        print("\n" + "=" * 60)
        print("📈 Summary:")
        print(f"   Total files: {len(results)}")
        print(f"   Total before: {total_before/1024/1024:.2f} MB")
        print(f"   Total after:  {total_after/1024/1024:.2f} MB")
        print(f"   Total saved:  {(total_before-total_after)/1024/1024:.2f} MB")
        print(f"   Average ratio: {(total_after/total_before)*100:.1f}%")
        
        # Step 5: Download (optional)
        print("\n📥 Download compressed files? (y/n): ", end="")
        choice = input().strip().lower()
        
        if choice == 'y':
            print("\nDownloading...")
            for result in results:
                output_name = f"compressed_{result['filename']}"
                print(f"   Downloading: {output_name}")
                download_file(result["id"], output_name)
            print("✅ All files downloaded!")
        
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
        print(f"   Response: {e.response.text}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

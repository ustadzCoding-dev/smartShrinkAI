#!/bin/bash
# SmartShrink AI - cURL API Examples
# 
# Contoh penggunaan API SmartShrink AI menggunakan cURL

# Configuration
API_BASE="http://localhost:8000"
API_KEY="demo-key-123"

echo "🤖 SmartShrink AI - cURL Examples"
echo "=================================="

# Example 1: Health Check
echo -e "\n1️⃣  Health Check"
echo "Command: curl $API_BASE/health"
curl -s "$API_BASE/health" | jq .

# Example 2: Get Compression Methods
echo -e "\n2️⃣  Get Compression Methods"
echo "Command: curl $API_BASE/compression_methods"
curl -s "$API_BASE/compression_methods" | jq .

# Example 3: Upload File
echo -e "\n3️⃣  Upload File"
echo "Command: curl -X POST $API_BASE/upload -H 'x-api-key: $API_KEY' -F 'file=@test.pdf'"
echo "Note: Replace 'test.pdf' with your file"
echo ""
read -p "Enter file path to upload: " FILE_PATH

if [ ! -f "$FILE_PATH" ]; then
    echo "❌ File not found: $FILE_PATH"
    exit 1
fi

UPLOAD_RESPONSE=$(curl -s -X POST "$API_BASE/upload" \
  -H "x-api-key: $API_KEY" \
  -F "file=@$FILE_PATH")

echo "$UPLOAD_RESPONSE" | jq .

FILE_ID=$(echo "$UPLOAD_RESPONSE" | jq -r '.file_id')
FILENAME=$(echo "$UPLOAD_RESPONSE" | jq -r '.filename')

if [ "$FILE_ID" == "null" ]; then
    echo "❌ Upload failed"
    exit 1
fi

echo "✅ Upload success! File ID: $FILE_ID"

# Example 4: Compress File
echo -e "\n4️⃣  Compress File"
echo "Command: curl -X POST $API_BASE/compress -H 'x-api-key: $API_KEY' -F 'file_id=$FILE_ID' -F 'method=ai'"

COMPRESS_RESPONSE=$(curl -s -X POST "$API_BASE/compress" \
  -H "x-api-key: $API_KEY" \
  -F "file_id=$FILE_ID" \
  -F "method=ai")

echo "$COMPRESS_RESPONSE" | jq .

SIZE_BEFORE=$(echo "$COMPRESS_RESPONSE" | jq -r '.size_before')
SIZE_AFTER=$(echo "$COMPRESS_RESPONSE" | jq -r '.size_after')
RATIO=$(echo "$COMPRESS_RESPONSE" | jq -r '.ratio')
METHOD=$(echo "$COMPRESS_RESPONSE" | jq -r '.compression_method')

echo "✅ Compression complete!"
echo "   Method: $METHOD"
echo "   Size before: $SIZE_BEFORE bytes"
echo "   Size after: $SIZE_AFTER bytes"
echo "   Ratio: $(echo "$RATIO * 100" | bc)%"

# Example 5: Get Result
echo -e "\n5️⃣  Get Result"
echo "Command: curl -X GET $API_BASE/result/$FILE_ID -H 'x-api-key: $API_KEY'"

RESULT_RESPONSE=$(curl -s -X GET "$API_BASE/result/$FILE_ID" \
  -H "x-api-key: $API_KEY")

echo "$RESULT_RESPONSE" | jq .

# Example 6: Download Compressed File
echo -e "\n6️⃣  Download Compressed File"
OUTPUT_FILE="compressed_$FILENAME"
echo "Command: curl -X GET $API_BASE/download/$FILE_ID -H 'x-api-key: $API_KEY' --output $OUTPUT_FILE"

curl -X GET "$API_BASE/download/$FILE_ID" \
  -H "x-api-key: $API_KEY" \
  --output "$OUTPUT_FILE"

if [ -f "$OUTPUT_FILE" ]; then
    echo "✅ Downloaded to: $OUTPUT_FILE"
    ls -lh "$OUTPUT_FILE"
else
    echo "❌ Download failed"
fi

# Example 7: Download Original File
echo -e "\n7️⃣  Download Original File (Optional)"
read -p "Download original file? (y/n): " DOWNLOAD_ORIGINAL

if [ "$DOWNLOAD_ORIGINAL" == "y" ]; then
    ORIGINAL_FILE="original_$FILENAME"
    echo "Command: curl -X GET $API_BASE/download/$FILE_ID?mode=original -H 'x-api-key: $API_KEY' --output $ORIGINAL_FILE"
    
    curl -X GET "$API_BASE/download/$FILE_ID?mode=original" \
      -H "x-api-key: $API_KEY" \
      --output "$ORIGINAL_FILE"
    
    if [ -f "$ORIGINAL_FILE" ]; then
        echo "✅ Downloaded to: $ORIGINAL_FILE"
        ls -lh "$ORIGINAL_FILE"
    fi
fi

# Example 8: Batch Compress
echo -e "\n8️⃣  Batch Compress (Example)"
echo "Command:"
cat << 'EOF'
curl -X POST http://localhost:8000/batch_compress \
  -H "x-api-key: demo-key-123" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {"file_id": "abc123", "method": "ai"},
      {"file_id": "def456", "method": "ai"}
    ]
  }'
EOF

echo -e "\n✅ All examples completed!"
echo "=================================="

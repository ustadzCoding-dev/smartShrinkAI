#!/usr/bin/env node
/**
 * SmartShrink AI - Basic Upload Example (Node.js)
 * 
 * Contoh sederhana upload dan kompresi file menggunakan JavaScript/Node.js.
 */

const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');
const path = require('path');

// Configuration
const API_BASE = 'http://localhost:8000';
const API_KEY = 'demo-key-123';

/**
 * Upload file ke SmartShrink AI
 * @param {string} filePath - Path ke file
 * @returns {Promise<object>} Upload result
 */
async function uploadFile(filePath) {
  const form = new FormData();
  form.append('file', fs.createReadStream(filePath));
  
  const response = await axios.post(`${API_BASE}/upload`, form, {
    headers: {
      ...form.getHeaders(),
      'x-api-key': API_KEY
    }
  });
  
  return response.data;
}

/**
 * Kompres file yang sudah diupload
 * @param {string} fileId - File ID dari upload
 * @param {string} method - Compression method
 * @returns {Promise<object>} Compression result
 */
async function compressFile(fileId, method = 'ai') {
  const form = new FormData();
  form.append('file_id', fileId);
  form.append('method', method);
  
  const response = await axios.post(`${API_BASE}/compress`, form, {
    headers: {
      ...form.getHeaders(),
      'x-api-key': API_KEY
    }
  });
  
  return response.data;
}

/**
 * Download file hasil kompresi
 * @param {string} fileId - File ID
 * @param {string} outputPath - Output path
 * @param {string} mode - 'compressed' or 'original'
 */
async function downloadFile(fileId, outputPath, mode = 'compressed') {
  const response = await axios.get(`${API_BASE}/download/${fileId}`, {
    headers: {
      'x-api-key': API_KEY
    },
    params: { mode },
    responseType: 'stream'
  });
  
  const writer = fs.createWriteStream(outputPath);
  response.data.pipe(writer);
  
  return new Promise((resolve, reject) => {
    writer.on('finish', resolve);
    writer.on('error', reject);
  });
}

/**
 * Format bytes to human readable
 * @param {number} bytes - Bytes
 * @returns {string} Formatted string
 */
function formatBytes(bytes) {
  return `${(bytes / 1024 / 1024).toFixed(2)} MB`;
}

/**
 * Main function
 */
async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0) {
    console.log('Usage: node basic_upload.js <file_path>');
    console.log('Example: node basic_upload.js document.pdf');
    process.exit(1);
  }
  
  const filePath = args[0];
  
  if (!fs.existsSync(filePath)) {
    console.error(`Error: File '${filePath}' not found`);
    process.exit(1);
  }
  
  console.log(`📤 Uploading: ${filePath}`);
  
  try {
    // Step 1: Upload
    const uploadResult = await uploadFile(filePath);
    const fileId = uploadResult.file_id;
    const filename = uploadResult.filename;
    console.log(`✅ Upload success! File ID: ${fileId}`);
    
    // Step 2: Compress
    console.log(`🗜️  Compressing with AI method...`);
    const compressResult = await compressFile(fileId, 'ai');
    
    const sizeBefore = compressResult.size_before;
    const sizeAfter = compressResult.size_after;
    const ratio = compressResult.ratio;
    const methodUsed = compressResult.compression_method;
    
    console.log(`✅ Compression complete!`);
    console.log(`   Method: ${methodUsed}`);
    console.log(`   Size before: ${sizeBefore.toLocaleString()} bytes (${formatBytes(sizeBefore)})`);
    console.log(`   Size after: ${sizeAfter.toLocaleString()} bytes (${formatBytes(sizeAfter)})`);
    console.log(`   Ratio: ${(ratio * 100).toFixed(1)}%`);
    console.log(`   Saved: ${formatBytes(sizeBefore - sizeAfter)}`);
    
    // Step 3: Download
    const outputFilename = `compressed_${filename}`;
    console.log(`📥 Downloading: ${outputFilename}`);
    await downloadFile(fileId, outputFilename);
    console.log(`✅ Downloaded to: ${outputFilename}`);
    
  } catch (error) {
    if (error.response) {
      console.error(`❌ HTTP Error: ${error.response.status}`);
      console.error(`   Response: ${JSON.stringify(error.response.data)}`);
    } else {
      console.error(`❌ Error: ${error.message}`);
    }
    process.exit(1);
  }
}

// Run if called directly
if (require.main === module) {
  main();
}

module.exports = { uploadFile, compressFile, downloadFile };

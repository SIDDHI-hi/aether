import React, { useState, useRef } from 'react';
import { apiClient } from '../api/client';

export default function UploadZone({ onJobStarted }) {
  const [isDragging, setIsDragging] = useState(false);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState(null);
  const fileInputRef = useRef(null);

  const handleFile = async (file) => {
    if (!file) return;
    setIsUploading(true);
    setError(null);

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await apiClient.post('/upload', formData);
      onJobStarted(response.data.job_id);
    } catch (err) {
      setError('Failed to upload file. Make sure the backend is running.');
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="card" style={{ marginBottom: '20px' }}>
      <div
        style={{
          border: `2px dashed ${isDragging ? '#4f9cf9' : '#333'}`,
          borderRadius: '8px',
          padding: '40px',
          textAlign: 'center',
          backgroundColor: isDragging ? 'rgba(79, 156, 249, 0.1)' : 'transparent',
          cursor: 'pointer',
          transition: 'all 0.3s ease'
        }}
        onDragOver={(e) => { e.preventDefault(); setIsDragging(true); }}
        onDragLeave={() => setIsDragging(false)}
        onDrop={(e) => {
          e.preventDefault();
          setIsDragging(false);
          handleFile(e.dataTransfer.files[0]);
        }}
        onClick={() => fileInputRef.current?.click()}
      >
        <input 
          type="file" 
          ref={fileInputRef} 
          style={{ display: 'none' }} 
          accept="image/png, image/jpeg, application/pdf, image/tiff"
          onChange={(e) => handleFile(e.target.files[0])}
        />
        {isUploading ? (
          <div style={{ color: '#4f9cf9' }}>Uploading to AI engine...</div>
        ) : (
          <div>
            <h3 style={{ margin: '0 0 10px 0' }}>Drop legacy diagram here</h3>
            <p style={{ margin: 0, color: '#888' }}>Supports PNG, PDF, TIFF</p>
          </div>
        )}
      </div>
      {error && <div style={{ color: '#ff4444', marginTop: '10px' }}>{error}</div>}
    </div>
  );
}
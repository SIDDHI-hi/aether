import React from 'react';

export default function ExportBar({ jobId }) {
  const baseUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

  const handleDownload = (format) => {
    if (!jobId) return;
    // Opens the download link directly in the browser
    window.open(`${baseUrl}/export/${jobId}?format=${format}`, '_blank');
  };

  const btnStyle = {
    background: '#2c313c',
    color: '#fff',
    border: '1px solid #444',
    padding: '8px 16px',
    borderRadius: '4px',
    cursor: jobId ? 'pointer' : 'not-allowed',
    opacity: jobId ? 1 : 0.5,
    marginRight: '10px',
    transition: 'background 0.2s'
  };

  return (
    <div style={{ marginTop: '20px', display: 'flex', alignItems: 'center' }}>
      <span style={{ marginRight: '15px', fontWeight: '500', color: '#888' }}>Export Outputs:</span>
      <button 
        style={btnStyle} 
        disabled={!jobId} 
        onClick={() => handleDownload('json')}
      >
        📄 Download JSON
      </button>
      <button 
        style={btnStyle} 
        disabled={!jobId} 
        onClick={() => handleDownload('csv')}
      >
        📊 Download CSV
      </button>
      <button 
        style={btnStyle} 
        disabled={!jobId} 
        onClick={() => alert("KBL Export coming soon in v2.0!")}
      >
        🔌 Download KBL
      </button>
    </div>
  );
}
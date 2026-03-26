import { useState, useEffect } from 'react';
import axios from 'axios'; // Standard axios for JSON gets

export function useJobPolling(jobId) {
  const [status, setStatus] = useState('idle'); // idle, processing, complete, error
  const [progress, setProgress] = useState(0);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (!jobId) return;

    setStatus('processing');
    const interval = setInterval(async () => {
      try {
        const baseUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';
        const response = await axios.get(`${baseUrl}/results/${jobId}`);
        
        setProgress(response.data.progress_percent);
        
        if (response.data.status === 'complete') {
          setResult({
            netlist: response.data.netlist_json,
            annotatedImage: response.data.annotated_image_base64
          });
          setStatus('complete');
          clearInterval(interval);
        } else if (response.data.status === 'failed') {
          setStatus('error');
          setError('Processing failed on the server.');
          clearInterval(interval);
        }
      } catch (err) {
        setStatus('error');
        setError(err.message);
        clearInterval(interval);
      }
    }, 2000); // Poll every 2 seconds

    return () => clearInterval(interval);
  }, [jobId]);

  return { status, progress, result, error };
}
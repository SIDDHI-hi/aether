import React, { useEffect, useRef, useState } from 'react';

export default function Twin3DEmbed({ netlist }) {
  const iframeRef = useRef(null);
  const [isReady, setIsReady] = useState(false);

  // Listen for Unity telling React "I am fully loaded"
  useEffect(() => {
    const handleMessage = (event) => {
      if (event.data === 'UNITY_READY') {
        setIsReady(true);
      }
    };
    window.addEventListener('message', handleMessage);
    return () => window.removeEventListener('message', handleMessage);
  }, []);

  // Send the netlist to Unity once both are ready
  useEffect(() => {
    if (isReady && netlist && iframeRef.current) {
      // Send JSON string to the iframe window
      iframeRef.current.contentWindow.postMessage(
        { type: 'LOAD_NETLIST', payload: JSON.stringify(netlist) }, 
        '*'
      );
    }
  }, [isReady, netlist]);

  return (
    <div className="card" style={{ height: '100%', padding: 0, overflow: 'hidden', position: 'relative' }}>
      {!isReady && (
        <div style={{ position: 'absolute', top: '50%', left: '50%', transform: 'translate(-50%, -50%)' }}>
          Loading 3D Engine...
        </div>
      )}
      {/* This points to the public folder where you will drop your Unity WebGL build.
        Ensure your Unity index.html is located at /unity/index.html in React's public dir.
      */}
      <iframe
        ref={iframeRef}
        src="/unity/index.html"
        style={{ width: '100%', height: '100%', border: 'none', background: '#0f1117' }}
        title="3D Digital Twin"
      />
    </div>
  );
}
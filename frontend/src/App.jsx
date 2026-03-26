import React, { useState } from 'react';
import DiagramViewer from './components/DiagramViewer';
import Twin3DEmbed from './components/Twin3DEmbed';

export default function App() {
  const [netlist, setNetlist] = useState(null);
  const [copied, setCopied] = useState(false);

  const handleCopyJSON = () => {
    navigator.clipboard.writeText(JSON.stringify(netlist, null, 2));
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', height: '100vh', padding: '20px' }}>
      <header style={{ marginBottom: '20px' }}>
        <h1 style={{ margin: 0 }}>Wire Harness Intelligence</h1>
        <p className="accent">Legacy drawings to Digital Twins in seconds</p>
      </header>
      
      {/* Main split view */}
      <div style={{ display: 'flex', gap: '20px', flex: 1, minHeight: '400px' }}>
        <div style={{ flex: 1 }}>
          <DiagramViewer imageUrl="/sample-diagram.png" netlist={netlist} />
        </div>
        <div className="card" style={{ width: '400px' }}>
          <h3>Extracted Netlist</h3>
          <button 
            onClick={handleCopyJSON}
            style={{ background: '#4f9cf9', border: 'none', padding: '10px', color: 'white', borderRadius: '4px', cursor: 'pointer' }}
          >
            {copied ? '✓ Copied!' : 'Copy Netlist JSON'}
          </button>
        </div>
      </div>

      {/* Unity 3D Bottom View */}
      <div style={{ height: '400px', marginTop: '20px' }}>
        <Twin3DEmbed netlist={netlist} />
      </div>
    </div>
  );
}
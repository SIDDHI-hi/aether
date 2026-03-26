import React, { useState } from 'react';

export default function NetlistTable({ netlist }) {
  const [activeTab, setActiveTab] = useState('components');

  if (!netlist) {
    return <div className="card" style={{ height: '100%' }}>No data extracted yet.</div>;
  }

  const tabStyle = (tabName) => ({
    padding: '10px 15px',
    cursor: 'pointer',
    background: activeTab === tabName ? '#4f9cf9' : 'transparent',
    color: activeTab === tabName ? '#fff' : '#888',
    border: 'none',
    borderRadius: '4px',
    fontWeight: '500'
  });

  const rowStyle = {
    borderBottom: '1px solid #333',
    padding: '10px 0',
    display: 'flex',
    justifyContent: 'space-between'
  };

  return (
    <div className="card" style={{ height: '100%', overflowY: 'auto' }}>
      {/* Tabs */}
      <div style={{ display: 'flex', gap: '10px', marginBottom: '20px', borderBottom: '1px solid #333', paddingBottom: '10px' }}>
        <button style={tabStyle('components')} onClick={() => setActiveTab('components')}>Connectors</button>
        <button style={tabStyle('connections')} onClick={() => setActiveTab('connections')}>Wires</button>
        <button style={tabStyle('splices')} onClick={() => setActiveTab('splices')}>Splices</button>
      </div>

      {/* Tab Content */}
      <div>
        {activeTab === 'components' && netlist.components.map(comp => (
          <div key={comp.id} style={rowStyle}>
            <span style={{ color: '#4f9cf9', fontWeight: 'bold' }}>{comp.id}</span>
            <span>{comp.label}</span>
            <span style={{ color: '#888' }}>{comp.pins.length} Pins</span>
          </div>
        ))}

        {activeTab === 'connections' && netlist.connections.map(conn => (
          <div key={conn.wire_id} style={rowStyle}>
            <span style={{ color: '#f9a826', fontWeight: 'bold' }}>{conn.wire_id}</span>
            <span>{conn.from_node} ➔ {conn.to_node}</span>
            <span style={{ color: conn.color }}>{conn.color}</span>
          </div>
        ))}

        {activeTab === 'splices' && netlist.splices.map(splice => (
          <div key={splice.id} style={rowStyle}>
            <span style={{ color: '#f9a826', fontWeight: 'bold' }}>{splice.id}</span>
            <span>{splice.label}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
import React, { useState } from 'react';
import { Stage, Layer, Image, Rect, Text, Group } from 'react-konva';
import useImage from 'use-image';

export default function DiagramViewer({ imageUrl, netlist }) {
  const [image] = useImage(imageUrl);
  const [hoveredId, setHoveredId] = useState(null);

  if (!netlist) return <div className="card">Waiting for processing...</div>;

  return (
    <div className="card" style={{ height: '100%', overflow: 'hidden' }}>
      <Stage width={800} height={600} scaleX={0.5} scaleY={0.5}>
        <Layer>
          {image && <Image image={image} />}
          
          {netlist.components.map((comp) => (
            <Group 
              key={comp.id}
              onMouseEnter={() => setHoveredId(comp.id)}
              onMouseLeave={() => setHoveredId(null)}
            >
              <Rect
                x={comp.bbox[0]}
                y={comp.bbox[1]}
                width={comp.bbox[2] - comp.bbox[0]}
                height={comp.bbox[3] - comp.bbox[1]}
                stroke={comp.type === 'connector' ? '#4f9cf9' : '#f9a826'}
                strokeWidth={4}
                fill={hoveredId === comp.id ? 'rgba(79, 156, 249, 0.3)' : 'transparent'}
              />
              {/* Hackathon Requirement: Confidence Badge */}
              <Rect
                x={comp.bbox[0]}
                y={comp.bbox[1] - 25}
                width={60}
                height={20}
                fill="#0f1117"
              />
              <Text
                x={comp.bbox[0] + 5}
                y={comp.bbox[1] - 20}
                text={`${comp.label} (${(comp.confidence * 100).toFixed(0)}%)`}
                fill="#4f9cf9"
                fontSize={16}
              />
            </Group>
          ))}
        </Layer>
      </Stage>
    </div>
  );
}
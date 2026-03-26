import networkx as nx
from typing import List, Dict, Optional
from pydantic import BaseModel

# --- Pydantic Schemas for Strict Output Validation ---
class ComponentNode(BaseModel):
    id: str
    type: str
    label: str
    pins: List[str]
    bbox: List[float]
    position_2d: List[float]
    confidence: float

class SpliceNode(BaseModel):
    id: str
    label: str
    bbox: List[float]
    position_2d: List[float]

class ConnectionEdge(BaseModel):
    wire_id: str
    from_node: str
    to_node: str
    color: str

class NetlistOutput(BaseModel):
    components: List[ComponentNode]
    splices: List[SpliceNode]
    connections: List[ConnectionEdge]

# --- Graph Building Logic ---
def assign_labels(components: List[Dict], ocr_data: List[Dict]) -> None:
    """Assigns the nearest OCR text to each component as its label."""
    for comp in components:
        comp['label'] = "UNKNOWN"
        cx = (comp['bbox'][0] + comp['bbox'][2]) / 2
        cy = (comp['bbox'][1] + comp['bbox'][3]) / 2
        
        min_dist = float('inf')
        for text_obj in ocr_data:
            tx = (text_obj['bbox'][0] + text_obj['bbox'][2]) / 2
            ty = (text_obj['bbox'][1] + text_obj['bbox'][3]) / 2
            dist = ((cx - tx)**2 + (cy - ty)**2)**0.5
            
            # If text is within 80px radius
            if dist < 80 and dist < min_dist:
                min_dist = dist
                comp['label'] = text_obj['text']

def build_netlist(detections: List[Dict], ocr_data: List[Dict], edges: List[tuple]) -> dict:
    """
    Constructs the NetworkX graph and exports the strictly validated JSON.
    """
    G = nx.Graph()
    
    # Filter out wires, we only want nodes for the graph
    components = [d for d in detections if d['class_name'] in ['connector', 'splice']]
    
    # Assign unique IDs if they don't have them yet
    for i, comp in enumerate(components):
        prefix = "C" if comp['class_name'] == 'connector' else "S"
        comp['id'] = f"{prefix}{i+1}"
        
    # Run spatial matching for labels
    assign_labels(components, ocr_data)
    
    # Build Graph Nodes
    for comp in components:
        cx = (comp['bbox'][0] + comp['bbox'][2]) / 2
        cy = (comp['bbox'][1] + comp['bbox'][3]) / 2
        
        G.add_node(comp['id'], 
                   type=comp['class_name'],
                   label=comp['label'],
                   bbox=comp['bbox'],
                   position_2d=[cx, cy],
                   confidence=comp.get('confidence', 0.99))

    # Build Graph Edges
    for wire_idx, (node_a, node_b) in enumerate(edges):
        G.add_edge(node_a, node_b, wire_id=f"W{wire_idx+1}", color="red")

    # Format for JSON Output
    output_components = []
    output_splices = []
    output_connections = []
    
    for node_id, data in G.nodes(data=True):
        if data['type'] == 'connector':
            # Mocking pin extraction based on label length for the demo
            mock_pins = [f"P{i+1}" for i in range(len(data['label']))] if data['label'] != "UNKNOWN" else ["P1", "P2"]
            output_components.append(ComponentNode(
                id=node_id, type=data['type'], label=data['label'], 
                pins=mock_pins, bbox=data['bbox'], position_2d=data['position_2d'], confidence=data['confidence']
            ))
        elif data['type'] == 'splice':
            output_splices.append(SpliceNode(
                id=node_id, label=data['label'], bbox=data['bbox'], position_2d=data['position_2d']
            ))

    for u, v, data in G.edges(data=True):
        # Defaulting to pin 1 for the demo visualization
        output_connections.append(ConnectionEdge(
            wire_id=data['wire_id'], from_node=f"{u}:P1", to_node=f"{v}:P1", color=data['color']
        ))

    # Validate and return as dictionary
    validated_netlist = NetlistOutput(
        components=output_components,
        splices=output_splices,
        connections=output_connections
    )
    
    return validated_netlist.model_dump()
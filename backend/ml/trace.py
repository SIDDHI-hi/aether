import cv2
import numpy as np
from typing import List, Dict, Tuple

def create_wire_skeleton(image_shape: Tuple[int, int], detections: List[Dict]) -> np.ndarray:
    """
    Creates a binary mask of all wire segments and reduces them to a 1-pixel skeleton.
    """
    # Create a blank black mask matching the image dimensions
    mask = np.zeros(image_shape[:2], dtype=np.uint8)
    
    # Draw white rectangles for every detected wire segment
    for det in detections:
        if det['class_name'] == 'wire_segment':
            x1, y1, x2, y2 = map(int, det['bbox'])
            cv2.rectangle(mask, (x1, y1), (x2, y2), 255, -1)
            
    # Apply morphological thinning to get the skeleton (requires opencv-contrib-python)
    # Fallback to standard erosion/dilation if ximgproc isn't available in standard cv2
    try:
        skeleton = cv2.ximgproc.thinning(mask)
    except AttributeError:
        # Hackathon fallback: simple skeletonization approximation
        kernel = np.ones((3,3), np.uint8)
        skeleton = cv2.erode(mask, kernel, iterations=1)
        
    return skeleton

def trace_connections(detections: List[Dict], image_shape: Tuple[int, int]) -> List[Tuple[str, str]]:
    """
    Determines which components are connected by tracing the wire skeleton.
    Returns a list of tuples representing edges: [('C1', 'C2'), ('C2', 'S1')]
    """
    skeleton = create_wire_skeleton(image_shape, detections)
    edges = []
    
    # Separate components from wires
    components = [d for d in detections if d['class_name'] in ['connector', 'splice']]
    
    # Hackathon Heuristic: Proximity-based bounding box connection
    # In a full production app, you would use a pixel-walking algorithm along the skeleton.
    # For a fast, demo-ready solution, we check if components share intersecting wire areas.
    
    for i, comp_a in enumerate(components):
        for j, comp_b in enumerate(components):
            if i >= j:
                continue
                
            # Calculate distance between centers
            xa1, ya1, xa2, ya2 = comp_a['bbox']
            xb1, yb1, xb2, yb2 = comp_b['bbox']
            
            center_a = ((xa1 + xa2) / 2, (ya1 + ya2) / 2)
            center_b = ((xb1 + xb2) / 2, (yb1 + yb2) / 2)
            
            # Draw a line between centers on the skeleton mask to see if a wire path exists
            path_mask = np.zeros_like(skeleton)
            cv2.line(path_mask, (int(center_a[0]), int(center_a[1])), 
                     (int(center_b[0]), int(center_b[1])), 255, 2)
            
            # If the logical AND of the drawn line and the skeleton has significant overlap, 
            # they are likely connected by a wire.
            intersection = cv2.bitwise_and(path_mask, skeleton)
            if np.sum(intersection) > 500: # Threshold for connection pixel mass
                edges.append((comp_a['id'], comp_b['id']))
                
    return edges
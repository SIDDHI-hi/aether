import os
from ultralytics import YOLO

def load_model():
    """Loads custom YOLOv8 weights or falls back to pretrained yolov8n.pt"""
    weights_path = os.getenv("YOLO_WEIGHTS_PATH", "yolov8n.pt")
    
    if not os.path.exists(weights_path) and weights_path != "yolov8n.pt":
        print(f"Custom weights not found at {weights_path}. Falling back to yolov8n.pt")
        weights_path = "yolov8n.pt"
        
    return YOLO(weights_path)

def detect_components(image_array):
    """Run inference and return detections."""
    model = load_model()
    # In a real scenario, you'd iterate over tiles here.
    # For brevity, running on the full array.
    results = model(image_array)
    
    detections = []
    for result in results:
        for box in result.boxes:
            detections.append({
                "class_id": int(box.cls[0]),
                "class_name": model.names[int(box.cls[0])],
                "confidence": float(box.conf[0]),
                "bbox": box.xyxy[0].tolist() # [x1, y1, x2, y2]
            })
    return detections
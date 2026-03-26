from paddleocr import PaddleOCR
import numpy as np

# Initialize OCR globally to avoid reloading into memory
ocr_engine = PaddleOCR(use_angle_cls=True, lang='en', show_log=False)

def extract_labels(image_array, detections):
    """Crops label regions and runs OCR, returning matched text."""
    extracted_texts = []
    
    for det in detections:
        if det['class_name'] == 'label_text':
            x1, y1, x2, y2 = map(int, det['bbox'])
            crop = image_array[y1:y2, x1:x2]
            
            if crop.size > 0:
                result = ocr_engine.ocr(crop, cls=True)
                if result and result[0]:
                    # Format: [[[[x,y],...], ('Text', confidence)], ...]
                    text = result[0][0][1][0]
                    conf = result[0][0][1][1]
                    extracted_texts.append({
                        "text": text,
                        "confidence": conf,
                        "bbox": det['bbox']
                    })
    return extracted_texts
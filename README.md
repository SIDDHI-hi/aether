# Wire Harness Intelligence 🔌
**Legacy drawings to Digital Twins in seconds.**

## Architecture
```text
[2D PDF/PNG] --> (FastAPI + YOLOv8 + PaddleOCR) --> [JSON Netlist] 
                                                          |
                                                          v
[PostgreSQL] <------------------------------------ [React UI]
                                                          |
                                                          v
                                                 [Unity WebGL Iframe]
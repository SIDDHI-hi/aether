from fastapi import APIRouter, UploadFile, File, BackgroundTasks, Depends
from sqlalchemy.orm import Session
import uuid
import time
from models.schema import Job, get_db

router = APIRouter()

def process_image_job(job_id: str, file_bytes: bytes, db: Session):
    """
    This is the orchestrator for the ML pipeline.
    It runs in the background so the HTTP request doesn't hang.
    """
    try:
        # Step 1: Preprocess
        db.query(Job).filter(Job.id == job_id).update({"progress_percent": 10})
        db.commit()
        
        # NOTE: We will import and call your ML functions here later
        # e.g., image_array = preprocess.run(file_bytes)
        # e.g., detections = detect.run(image_array)
        # e.g., ocr_data = ocr.run(image_array, detections)
        # e.g., netlist = netlist.generate(detections, ocr_data)
        
        # Simulating heavy ML processing for now...
        time.sleep(3) 
        
        # Step 5: Save Results
        db.query(Job).filter(Job.id == job_id).update({
            "status": "complete",
            "progress_percent": 100,
            "netlist_json": {"components": [], "connections": []}, # Mock final JSON
            "annotated_image_base64": "data:image/png;base64,..." # Mock Base64
        })
        db.commit()

    except Exception as e:
        db.query(Job).filter(Job.id == job_id).update({"status": "failed"})
        db.commit()

@app.post("/upload")
async def upload_diagram(
    background_tasks: BackgroundTasks, 
    file: UploadFile = File(...), 
    db: Session = Depends(get_db)
):
    job_id = str(uuid.uuid4())
    file_bytes = await file.read()
    
    # Create the job in the database
    new_job = Job(id=job_id, status="processing", progress_percent=0)
    db.add(new_job)
    db.commit()

    # Hand off the heavy lifting to the background task
    background_tasks.add_task(process_image_job, job_id, file_bytes, db)

    return {"job_id": job_id, "status": "processing"}
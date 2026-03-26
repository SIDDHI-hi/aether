from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.schema import Job, get_db

router = APIRouter()

@router.get("/results/{job_id}")
def get_results(job_id: str, db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
        
    return {
        "job_id": job.id,
        "status": job.status,
        "progress_percent": job.progress_percent,
        "netlist_json": job.netlist_json,
        "annotated_image_base64": job.annotated_image_base64
    }
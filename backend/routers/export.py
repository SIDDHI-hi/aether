from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import Response
from sqlalchemy.orm import Session
import json
from models.schema import Job, get_db

router = APIRouter()

@router.get("/export/{job_id}")
def export_netlist(job_id: str, format: str = "json", db: Session = Depends(get_db)):
    job = db.query(Job).filter(Job.id == job_id).first()
    
    if not job or job.status != "complete":
        raise HTTPException(status_code=404, detail="Job not complete or not found")

    if format == "json":
        return Response(
            content=json.dumps(job.netlist_json, indent=2), 
            media_type="application/json",
            headers={"Content-Disposition": f"attachment; filename=netlist_{job_id}.json"}
        )
    elif format == "csv":
        # Logic to convert JSON graph to CSV rows goes here
        csv_content = "wire_id,from,to,color\nW1,C1:A1,C2:B3,red"
        return Response(
            content=csv_content, 
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename=netlist_{job_id}.csv"}
        )
    else:
        raise HTTPException(status_code=400, detail="Unsupported format. Use json or csv.")
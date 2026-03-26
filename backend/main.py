from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import upload, results, export

app = FastAPI(title="Wire Harness Intelligence API")

# Allow React frontend to communicate with the FastAPI backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the routers
app.include_router(upload.router, prefix="/api", tags=["Upload"])
app.include_router(results.router, prefix="/api", tags=["Results"])
app.include_router(export.router, prefix="/api", tags=["Export"])

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Wire Harness Backend API"}

from fastapi import FastAPI

app = FastAPI(
    title="GosDolg API",
    description="Satirical tax management platform",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {
        "application": "GosDolg",
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "backend",
    }

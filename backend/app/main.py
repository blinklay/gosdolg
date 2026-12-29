
from fastapi import FastAPI

from app.api.v1.router import api_router


app = FastAPI(
    title="GosDolg API",
    description="Satirical tax management platform",
    version="0.1.0",
)

app.include_router(api_router)


@app.get("/")
async def root():
    return {
        "application": "GosDolg",
        "status": "running",
        "version": "0.1.0",
    }

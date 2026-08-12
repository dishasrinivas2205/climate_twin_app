from fastapi import FastAPI
from backend.api.climate import router as climate_router


app = FastAPI(
    title="India Climate Digital Twin API",
    description="AI-powered climate intelligence platform using Indian national datasets.",
    version="0.1.0",
)

app.include_router(climate_router)


@app.get("/")
def root():
    return {
        "project": "India Climate Digital Twin",
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
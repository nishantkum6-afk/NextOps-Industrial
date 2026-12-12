
from fastapi import FastAPI

app = FastAPI(
    title="NextOps Industrial API",
    description="Industrial Digital Twin Monitoring System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to NextOps Industrial",
        "status": "Backend Running Successfully"
    }

@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "service": "NextOps Backend"
    }
 
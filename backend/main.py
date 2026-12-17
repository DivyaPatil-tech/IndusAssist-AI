from fastapi import FastAPI
from backend.routes.chat import router as chat_router
from pathlib import Path
from fastapi.staticfiles import StaticFiles

# Create FastAPI application
app = FastAPI(
    title="IndusAssist AI",
    description="AI Industrial Equipment Troubleshooting and Maintenance Assistant",
    version="1.0.0"
)

app.include_router(chat_router, prefix="/api")

# Home API endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to IndusAssist AI",
        "project": "Industrial Equipment Troubleshooting Assistant",
        "status": "Running successfully"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "application": "IndusAssist AI"
    }

PROJECT_DIR = Path(__file__).resolve().parents[1]

app.mount(
    "/app",
    StaticFiles(
        directory=str(PROJECT_DIR / "frontend"),
        html=True
    ),
    name="frontend"
)
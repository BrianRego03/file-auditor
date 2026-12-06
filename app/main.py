from fastapi import FastAPI

from app.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Memora",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
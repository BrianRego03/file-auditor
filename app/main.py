from fastapi import FastAPI

from app.config import settings
from app.routers import media_roots
from app.routers import scans


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(media_roots.router)
app.include_router(scans.router)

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
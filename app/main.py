from fastapi import FastAPI

from app.config import settings
from app.routers import media_roots
from app.routers import scans
from app.routers import media


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(media_roots.router)
app.include_router(scans.router)
app.include_router(media.router)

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
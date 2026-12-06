from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import MediaRoot


router = APIRouter(
    prefix="/media-roots",
    tags=["Media Roots"]
)


@router.post("/")
def register_media_root(
    name: str,
    root_path: str,
    db: Session = Depends(get_db)
):
    existing_root = db.query(MediaRoot).filter(
        MediaRoot.root_path == root_path
    ).first()

    if existing_root:
        raise HTTPException(
            status_code=400,
            detail="This directory is already registered"
        )

    media_root = MediaRoot(
        name=name,
        root_path=root_path
    )

    db.add(media_root)
    db.commit()
    db.refresh(media_root)

    return media_root


@router.get("/")
def get_media_roots(
    db: Session = Depends(get_db)
):
    return db.query(MediaRoot).all()
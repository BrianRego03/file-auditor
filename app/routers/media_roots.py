from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from pathlib import Path

from app.database import get_db
from app.models import MediaRoot

from app.schemas.media_root import (
    MediaRootCreate,
    MediaRootResponse
)


router = APIRouter(
    prefix="/media-roots",
    tags=["Media Roots"]
)


@router.post("/", response_model=MediaRootResponse)
def register_media_root(
    request: MediaRootCreate,
    db: Session = Depends(get_db)
):

    try:
        directory = Path(request.root_path).expanduser().resolve(
            strict=True
        )
    except (OSError, RuntimeError):
        raise HTTPException(
            status_code=400,
            detail="Directory does not exist or cannot be accessed"
        )

    if not directory.is_dir():
        raise HTTPException(
            status_code=400,
            detail="The supplied path is not a directory"
        )

    normalized_path = str(directory)

    existing_root = db.query(MediaRoot).filter(
        MediaRoot.root_path == normalized_path
    ).first()

    if existing_root:
        raise HTTPException(
            status_code=400,
            detail="This directory is already registered"
        )

    media_root = MediaRoot(
        name=request.name,
        root_path=normalized_path
    )

    db.add(media_root)
    db.commit()
    db.refresh(media_root)

    return media_root


@router.get("/", response_model=list[MediaRootResponse])
def get_media_roots(
    db: Session = Depends(get_db)
):
    return db.query(MediaRoot).all()


@router.patch("/{root_id}/deactivate", response_model=MediaRootResponse)
def deactivate_media_root(
    root_id: int,
    db: Session = Depends(get_db)
):
    media_root = db.query(MediaRoot).filter(
        MediaRoot.id == root_id
    ).first()

    if not media_root:
        raise HTTPException(
            status_code=404,
            detail="Media root not found"
        )

    if not media_root.is_active:
        raise HTTPException(
            status_code=400,
            detail="Media root is already inactive"
        )

    media_root.is_active = False

    db.commit()
    db.refresh(media_root)

    return media_root


@router.patch("/{root_id}/activate", response_model=MediaRootResponse)
def activate_media_root(
    root_id: int,
    db: Session = Depends(get_db)
):
    media_root = db.query(MediaRoot).filter(
        MediaRoot.id == root_id
    ).first()

    if not media_root:
        raise HTTPException(
            status_code=404,
            detail="Media root not found"
        )

    if media_root.is_active:
        raise HTTPException(
            status_code=400,
            detail="Media root is already active"
        )

    media_root.is_active = True

    db.commit()
    db.refresh(media_root)

    return media_root
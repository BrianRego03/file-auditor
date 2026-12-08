from pathlib import Path

from fastapi import APIRouter, Depends, Query, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import MediaFile, MediaRoot
from app.schemas.media import MediaFileResponse


router = APIRouter(
    prefix="/media",
    tags=["Media"]
)


@router.get("/", response_model=list[MediaFileResponse])
def get_media_files(
    root_id: int | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db)
):
    query = db.query(MediaFile)

    if root_id is not None:
        query = query.filter(
            MediaFile.root_id == root_id
        )

    media_files = query.order_by(
        MediaFile.id.desc()
    ).offset(skip).limit(limit).all()

    return media_files


@router.get("/{media_id}/file")
def get_media_file(
    media_id: int,
    db: Session = Depends(get_db)
):
    media_file = db.query(MediaFile).filter(
        MediaFile.id == media_id
    ).first()

    if not media_file:
        raise HTTPException(
            status_code=404,
            detail="Media file not found"
        )

    if not media_file.is_available:
        raise HTTPException(
            status_code=404,
            detail="Media file is unavailable"
        )

    media_root = db.query(MediaRoot).filter(
        MediaRoot.id == media_file.root_id
    ).first()

    if not media_root:
        raise HTTPException(
            status_code=404,
            detail="Media root not found"
        )

    try:
        root_path = Path(media_root.root_path).resolve(strict=True)

        file_path = (
            root_path / media_file.relative_path
        ).resolve(strict=True)

        # Ensure the resolved file is inside the registered root.
        file_path.relative_to(root_path)

    except (OSError, ValueError, RuntimeError):
        raise HTTPException(
            status_code=404,
            detail="Media file does not exist or is outside the registered directory"
        )

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Media file not found"
        )

    return FileResponse(
        path=file_path,
        media_type=media_file.mime_type,
        filename=media_file.filename
    )

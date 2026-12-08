
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import MediaFile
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

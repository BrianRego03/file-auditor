
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import MediaRoot, ScanJob
from app.schemas.scan import ScanJobResponse


router = APIRouter(
    prefix="/scans",
    tags=["Scans"]
)


@router.post("/{root_id}", response_model=ScanJobResponse)
def start_scan(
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
            detail="Cannot scan an inactive media root"
        )

    scan_job = ScanJob(
        root_id=media_root.id,
        status="pending"
    )

    db.add(scan_job)
    db.commit()
    db.refresh(scan_job)

    return scan_job

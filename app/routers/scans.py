
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import MediaRoot, ScanJob
from app.schemas.scan import ScanJobResponse
from app.services.scan_service import run_scan_job


router = APIRouter(
    prefix="/scans",
    tags=["Scans"]
)

@router.get("/{scan_id}", response_model=ScanJobResponse)
def get_scan_status(
    scan_id: int,
    db: Session = Depends(get_db)
):
    scan_job = db.query(ScanJob).filter(
        ScanJob.id == scan_id
    ).first()

    if not scan_job:
        raise HTTPException(
            status_code=404,
            detail="Scan job not found"
        )

    return scan_job


@router.post("/{root_id}", response_model=ScanJobResponse)
def start_scan(
    root_id: int,
    background_tasks: BackgroundTasks,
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

    background_tasks.add_task(
        run_scan_job,
        scan_job.id
    )

    return scan_job

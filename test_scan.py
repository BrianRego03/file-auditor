from app.database import SessionLocal
from app.models import ScanJob
from app.services.scan_service import process_scan_job


db = SessionLocal()

try:
    scan_job = db.query(ScanJob).filter(
        ScanJob.id == 1
    ).first()

    if not scan_job:
        print("Scan job not found")
    else:
        process_scan_job(db, scan_job)

        db.refresh(scan_job)

        print("Scan completed!")
        print("Status:", scan_job.status)
        print("Files found:", scan_job.files_found)
        print("Files processed:", scan_job.files_processed)
        print("Files skipped:", scan_job.files_skipped)
        print("Errors:", scan_job.errors_count)

finally:
    db.close()
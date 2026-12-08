
import os

from datetime import datetime, timezone
from pathlib import Path

from sqlalchemy.orm import Session

from app.models import MediaRoot, MediaFile, ScanJob
from app.services.image_utils import (
    is_supported_image,
    calculate_sha256,
    extract_image_metadata
)

from app.database import SessionLocal


def process_scan_job(
    db: Session,
    scan_job: ScanJob
):
    media_root = db.query(MediaRoot).filter(
        MediaRoot.id == scan_job.root_id
    ).first()

    if not media_root or not media_root.is_active:
        raise ValueError("Media root does not exist or is inactive")

    root_path = Path(media_root.root_path).resolve(strict=True)

    if not root_path.is_dir():
        raise ValueError("Registered media root is not a directory")

    scan_job.status = "running"
    scan_job.started_at = datetime.now(timezone.utc)
    scan_job.files_found = 0
    scan_job.files_processed = 0
    scan_job.files_skipped = 0
    scan_job.errors_count = 0

    db.commit()

    seen_relative_paths = set()

    try:
        def handle_walk_error(error):
            raise error

        for current_dir, dirnames, filenames in os.walk(
            root_path,
            followlinks=False,
            onerror=handle_walk_error
        ):
            current_path = Path(current_dir)

            # Do not traverse symbolic-link directories.
            dirnames[:] = [
                dirname for dirname in dirnames
                if not (current_path / dirname).is_symlink()
            ]

            for filename in filenames:
                file_path = current_path / filename

                if file_path.is_symlink():
                    continue

                if not is_supported_image(file_path):
                    continue

                scan_job.files_found += 1

                try:
                    with db.begin_nested():
                        resolved_path = file_path.resolve(strict=True)

                        resolved_path.relative_to(root_path)

                        if not resolved_path.is_file():
                            scan_job.files_skipped += 1
                            continue

                        relative_path = resolved_path.relative_to(
                                                root_path
                                            ).as_posix()

                        seen_relative_paths.add(relative_path)

                        metadata = extract_image_metadata(resolved_path)

                        if metadata is None:
                            scan_job.files_skipped += 1
                            continue

                        file_stat = resolved_path.stat()
                        file_hash = calculate_sha256(resolved_path)



                        media_file = db.query(MediaFile).filter(
                            MediaFile.root_id == media_root.id,
                            MediaFile.relative_path == relative_path
                        ).first()

                        file_data = {
                            "filename": resolved_path.name,
                            "original_path": str(resolved_path),
                            "relative_path": relative_path,
                            "extension": resolved_path.suffix.lower(),
                            "mime_type": metadata["mime_type"],
                            "file_size": file_stat.st_size,
                            "width": metadata["width"],
                            "height": metadata["height"],
                            "modified_at": datetime.fromtimestamp(
                                file_stat.st_mtime,
                                tz=timezone.utc
                            ),
                            "sha256": file_hash,
                            "is_available": True
                        }

                        if media_file:
                            for key, value in file_data.items():
                                setattr(media_file, key, value)
                        else:
                            media_file = MediaFile(
                                root_id=media_root.id,
                                **file_data
                            )

                            db.add(media_file)

                    scan_job.files_processed += 1

                except Exception:
                    scan_job.errors_count += 1

        indexed_files = db.query(MediaFile).filter(
            MediaFile.root_id == media_root.id
        ).all()

        for indexed_file in indexed_files:
            if indexed_file.relative_path not in seen_relative_paths:
                indexed_file.is_available = False

        media_root.last_scanned_at = datetime.now(timezone.utc)

        scan_job.status = "completed"
        scan_job.completed_at = datetime.now(timezone.utc)

        db.commit()

    except Exception as error:
        db.rollback()

        scan_job.status = "failed"
        scan_job.error_message = str(error)
        scan_job.completed_at = datetime.now(timezone.utc)

        db.commit()
        raise


def run_scan_job(scan_job_id: int):
    db = SessionLocal()

    try:
        scan_job = db.query(ScanJob).filter(
            ScanJob.id == scan_job_id
        ).first()

        if not scan_job:
            return

        process_scan_job(db, scan_job)

    except Exception as error:
        db.rollback()

        scan_job = db.query(ScanJob).filter(
            ScanJob.id == scan_job_id
        ).first()

        if scan_job:
            scan_job.status = "failed"
            scan_job.error_message = str(error)
            scan_job.completed_at = datetime.now(timezone.utc)

            db.commit()

        print("Scan job failed:", error)

    finally:
        db.close()

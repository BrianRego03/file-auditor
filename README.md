# Memora – Local Media Organizer

Memora is a local-first media organization and management application designed to help users organize large collections of images and videos, identify duplicate media, and eventually search their collections using AI-powered visual understanding.

The project aims to simplify managing unorganized media collections by combining filesystem scanning, metadata extraction, duplicate detection, image similarity analysis, and intelligent search.

The backend is built using **Python, FastAPI, PostgreSQL, and SQLAlchemy**, with Alembic for database schema migrations.

> **Project Status:** Backend foundation and initial database/API functionality are implemented. Media scanning, duplicate detection, AI-powered organization, and intelligent search are planned development stages.

## Features

### Currently Implemented

#### Media Root Management
- Register local directories as media roots.
- Validate that registered paths exist and point to accessible directories.
- Normalize directory paths before storing them.
- Prevent duplicate registration of the same directory.
- Retrieve all registered media roots.
- Activate and deactivate registered media roots.
- Maintain creation timestamps and last-scanned metadata.

#### Scan Job Management
- Create scan jobs associated with registered media roots.
- Prevent scan initiation for inactive or nonexistent media roots.
- Persist scan job information in PostgreSQL.
- Retrieve individual scan job status and processing statistics.
- Track files found, processed, skipped, and errors.

**Note:** Scan-job creation and status tracking are implemented. The actual filesystem scanning and media-processing pipeline are planned.

#### Database and Configuration
- SQLAlchemy-based database models.
- Pydantic request and response schemas.
- Alembic database migrations.
- Environment-based application configuration.
- Database session management through FastAPI dependencies.

## Planned Media Organization Capabilities

The following capabilities represent the intended functionality of Memora.

### Media Scanning and Metadata Extraction
- Recursively scan registered directories.
- Identify supported image and video files.
- Extract file metadata, including size, format, timestamps, and dimensions.
- Organize media using available date information.
- Group media into year/month-based collections.
- Track changes between filesystem contents and database records.

### Duplicate Detection
- Identify potential duplicate images.
- Compare media using file metadata and image similarity.
- Group duplicate candidates for review.
- Support collections containing more than two duplicate or similar files.
- Distinguish exact duplicates from visually similar images.

### Media Cleanup Modes

The application is intended to support multiple cleanup modes with different levels of automation and safety.

| Mode | Intended Behaviour |
|---|---|
| Safe Manual | Allow users to review and select duplicates before moving them into a designated duplicates directory. |
| Production Manual | Allow users to permanently delete selected duplicates after review. |
| Safe Agentic | Allow an AI agent to identify and copy duplicate candidates while preserving originals for user review. |
| Production Agentic | Allow an AI agent to execute approved cleanup and deletion operations with greater autonomy. |

The different modes are intended to provide control over how aggressively media cleanup is performed.

### AI-Powered Image Search
- Generate image embeddings for visual similarity searches.
- Store image vectors in PostgreSQL using pgvector.
- Retrieve visually similar images using vector similarity.
- Support natural-language queries against the indexed media collection.
- Explore locally hosted vision-language models through Ollama.

The intended approach prioritizes local image processing and inference rather than requiring cloud-based image services.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| FastAPI | REST API development |
| SQLAlchemy | Database models and persistence |
| PostgreSQL | Relational data storage |
| Alembic | Database schema migrations |
| Pydantic | Request validation and configuration |
| Uvicorn | ASGI application server |
| Pillow | Image processing |
| ImageHash | Perceptual image hashing |
| NumPy | Numerical operations |
| SciPy | Scientific and image-processing operations |
| PyWavelets | Wavelet-based image processing |
| Ollama | Planned local AI inference |
| pgvector | Planned vector storage and similarity search |

## Architecture

Memora follows a backend-first architecture, with FastAPI handling API requests and PostgreSQL storing application metadata and processing information.

### Current Architecture

```text
                 CLIENT
                   |
                   v
          +------------------+
          |    FastAPI       |
          |                  |
          |  Main Application|
          |  Routers         |
          |  Pydantic Schemas|
          +------------------+
                   |
          +--------+--------+
          |                 |
          v                 v
   +-------------+   +-------------+
   | Media Roots |   | Scan Jobs   |
   | Management  |   | Management  |
   +-------------+   +-------------+
          |                 |
          +--------+--------+
                   |
                   v
          +------------------+
          |   SQLAlchemy     |
          |   ORM            |
          +------------------+
                   |
                   v
          +------------------+
          |   PostgreSQL     |
          |                  |
          |   media_roots    |
          |   scan_jobs      |
          +------------------+
```

### Planned Media Processing Architecture

```text
       Registered Media Directory
                   |
                   v
          Filesystem Scanner
                   |
                   v
          Metadata Extraction
                   |
                   v
          Media Classification
                   |
             +-----+-----+
             |           |
             v           v
       Image Files    Video Files
             |
             v
       Duplicate Detection
             |
             v
       Similarity Analysis
             |
             v
       Review / Cleanup
             |
             v
       Organized Collection
```

The AI search pipeline is planned as a separate capability that will build on the media indexing infrastructure.

## Project Structure

The current repository follows a modular FastAPI structure.

```text
file-auditor/
│
├── app/
│   ├── main.py
│   │
│   ├── config.py
│   ├── database.py
│   │
│   ├── models/
│   │   ├── media_root.py
│   │   └── scan.py
│   │
│   ├── schemas/
│   │   ├── media_root.py
│   │   └── scan.py
│   │
│   └── routers/
│       ├── media_roots.py
│       └── scans.py
│
├── migrations/
│
├── .vscode/
├── alembic.ini
├── requirements.txt
├── test_db.py
└── README.md
```

## API Endpoints

The currently implemented endpoints are listed below.

### Application

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome message and status |
| GET | `/health` | Application health check |

### Media Roots

| Method | Endpoint | Description |
|---|---|---|
| POST | `/media-roots/` | Register a media directory |
| GET | `/media-roots/` | Retrieve registered media directories |
| PATCH | `/media-roots/{root_id}/activate` | Activate a media root |
| PATCH | `/media-roots/{root_id}/deactivate` | Deactivate a media root |

Example request:

```json
{
    "name": "Personal Photos",
    "root_path": "D:\\Media\\Photos"
}
```

### Scan Jobs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/scans/{root_id}` | Create a scan job for a registered media root |
| GET | `/scans/{scan_id}` | Retrieve scan job information and status |

Scan job records currently track:

- Job ID and associated media root.
- Job status.
- Number of files found.
- Number of files processed.
- Number of files skipped.
- Number of errors.
- Error message, if applicable.
- Start and completion timestamps.

These endpoints currently provide scan-job creation and retrieval, not execution of the complete scanning pipeline.

## Database Design

The current database contains the following primary entities.

### MediaRoot

Represents a directory registered for media management.

| Column | Description |
|---|---|
| `id` | Primary key |
| `name` | User-defined directory name |
| `root_path` | Normalized absolute filesystem path |
| `is_active` | Whether the directory is active |
| `last_scanned_at` | Timestamp of the last scan |
| `created_at` | Record creation timestamp |

### ScanJob

Represents a scan request associated with a media root.

| Column | Description |
|---|---|
| `id` | Primary key |
| `root_id` | Foreign key referencing MediaRoot |
| `status` | Current job status |
| `files_found` | Number of files discovered |
| `files_processed` | Number of files processed |
| `files_skipped` | Number of files skipped |
| `errors_count` | Number of processing errors |
| `error_message` | Error information |
| `started_at` | Scan start timestamp |
| `completed_at` | Scan completion timestamp |
| `created_at` | Job creation timestamp |

Database schema changes are managed using Alembic migrations.

## Installation and Setup

### Prerequisites

- Python 3.12 or a compatible Python version.
- PostgreSQL.
- Git.
- pip.

### 1. Clone the Repository

```bash
git clone https://github.com/BrianRego03/file-auditor.git

cd file-auditor
```

### 2. Create a Virtual Environment

Windows:

```bash
python -m venv .venv

.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE file_auditor;
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
APP_NAME=Memora
APP_VERSION=1.0.0
DEBUG=True

DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/file_auditor
```

Replace the database credentials with your local PostgreSQL configuration.

### 6. Apply Database Migrations

```bash
alembic upgrade head
```

### 7. Start the Application

```bash
uvicorn app.main:app --reload
```

The application runs at:

```text
http://127.0.0.1:8000
```

### API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Development

### Running the Application

```bash
uvicorn app.main:app --reload
```

### Running Database Migrations

Apply migrations:

```bash
alembic upgrade head
```

Generate a new migration:

```bash
alembic revision --autogenerate -m "migration description"
```

Review generated migrations before applying them.

## To Be Implemented

The following are planned development stages and are not yet implemented as complete application features.

### Phase 1 – Filesystem Scanning
- Implement recursive filesystem traversal.
- Identify supported image and video formats.
- Extract file metadata.
- Persist discovered media records.
- Implement scan execution and progress updates.
- Handle inaccessible files and filesystem errors.
- Support incremental scanning.

### Phase 2 – Duplicate Detection
- Implement exact duplicate detection.
- Introduce perceptual hashing for visually similar images.
- Compare metadata and image characteristics.
- Group duplicate candidates.
- Support multiple duplicates within a group.
- Provide duplicate review functionality.

### Phase 3 – Media Organization
- Organize media using year/month-based grouping.
- Use available timestamps and filename information.
- Provide a preview of proposed file operations.
- Implement safe file movement and recovery mechanisms.
- Prevent accidental modification or loss of original media.

### Phase 4 – Cleanup Modes
- Implement Safe Manual cleanup.
- Implement Production Manual cleanup.
- Implement Safe Agentic cleanup.
- Implement Production Agentic cleanup.
- Add operation logs and rollback/recovery mechanisms.
- Introduce safeguards and user approval for destructive operations.

### Phase 5 – AI and Semantic Image Search
- Implement image embedding generation.
- Evaluate local image embedding models.
- Store embeddings using PostgreSQL and pgvector.
- Implement vector similarity search.
- Support natural-language image retrieval.
- Integrate local vision-language models through Ollama.
- Explore LangGraph for agentic workflows.

### Phase 6 – User Interface
- Build a web interface for managing media roots.
- Display scan progress and results.
- Provide image previews and duplicate groups.
- Implement interactive media review and cleanup.
- Provide a natural-language search interface.

### Phase 7 – Testing and Reliability
- Add automated tests for filesystem operations.
- Test duplicate detection accuracy.
- Test large media collections.
- Handle interrupted scans and application restarts.
- Validate cleanup safety and recovery operations.
- Improve logging and error reporting.

## Project Goals

Memora aims to become a local-first media management system that combines traditional filesystem operations with computer vision and AI-assisted organization.

The primary goals are:

- Keep personal media collections organized.
- Reduce storage waste caused by duplicate files.
- Make media discovery easier.
- Provide users with control over potentially destructive operations.
- Use locally hosted AI models to enable intelligent media search.
- Support large media collections without requiring cloud-based media processing.

---

**Author:** [Brian Rego](https://github.com/BrianRego03)

**Repository:** [file-auditor](https://github.com/BrianRego03/file-auditor)
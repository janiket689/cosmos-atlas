# Cosmos Atlas Backend

FastAPI backend scaffold for Cosmos Atlas.

## Local setup

```bash
cd backend
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

The app reads `DATABASE_URL` from the repository root `.env` when run from the
root, or from `backend/.env` when run inside `backend`. Copy
`backend/.env.example` as needed.

## Run

```bash
uvicorn app.main:app --reload
```

Health checks:

- `GET /api/v1/health`
- `GET /api/v1/db-health`

## Migrations

```bash
alembic upgrade head
alembic revision --autogenerate -m "message"
```

## Quality

```bash
pytest
ruff check .
ruff format .
pre-commit install
```

## Data Ingestion

CSV and JSON ingestion is available for `galaxies`, `stars`, `planets`, and
`black_holes`.

```bash
python scripts/ingest.py --entity stars --file data/stars.csv
```

Rows are validated before loading, unknown columns are ignored, invalid rows are
logged and skipped, and valid rows are upserted in a single transaction.

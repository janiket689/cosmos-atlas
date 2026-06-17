from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.db.session import SessionLocal, get_engine  # noqa: E402
from loaders.file_reader import read_input_file  # noqa: E402
from loaders.transform import prepare_dataframe  # noqa: E402
from loaders.upsert import upsert_records  # noqa: E402
from validators.records import SchemaValidationError, validate_dataframe  # noqa: E402
from validators.schemas import ENTITY_SCHEMAS  # noqa: E402

logger = logging.getLogger("cosmos_atlas.ingest")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ingest Cosmos Atlas data files.")
    parser.add_argument(
        "--entity",
        choices=sorted(ENTITY_SCHEMAS),
        required=True,
        help="Entity type to ingest.",
    )
    parser.add_argument(
        "--file",
        required=True,
        type=Path,
        help="CSV or JSON file to ingest.",
    )
    return parser.parse_args()


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    )


def ingest(entity: str, file_path: Path) -> int:
    schema = ENTITY_SCHEMAS[entity]
    dataframe = read_input_file(file_path)

    with SessionLocal(bind=get_engine()) as session, session.begin():
        prepared_dataframe = prepare_dataframe(entity, dataframe, session)
        validation_result = validate_dataframe(schema, prepared_dataframe)

        for column in validation_result.ignored_columns:
            logger.warning("Ignoring unknown column for %s: %s", entity, column)

        for skipped_row in validation_result.skipped_rows:
            logger.error(
                "Skipping row %s: %s",
                skipped_row.row_number,
                skipped_row.reason,
            )

        if not validation_result.records:
            logger.warning("No valid %s records found in %s", entity, file_path)
            return 0

        loaded_count = upsert_records(
            session=session,
            model=schema.model,
            records=validation_result.records,
            conflict_columns=schema.conflict_columns,
        )

    logger.info(
        "Loaded %s %s records from %s; skipped %s rows",
        loaded_count,
        entity,
        file_path,
        len(validation_result.skipped_rows),
    )
    return loaded_count


def main() -> int:
    configure_logging()
    args = parse_args()

    try:
        ingest(args.entity, args.file)
    except (OSError, SchemaValidationError, ValueError) as exc:
        logger.error("Ingestion failed: %s", exc)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

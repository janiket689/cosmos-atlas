from collections.abc import Sequence
from typing import Any

from app.db.base import Base
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session


def upsert_records(
    session: Session,
    model: type[Base],
    records: Sequence[dict[str, Any]],
    conflict_columns: Sequence[str],
) -> int:
    if not records:
        return 0

    table = model.__table__
    table_columns = {column.name for column in table.columns}
    filtered_records = [
        {key: value for key, value in record.items() if key in table_columns}
        for record in records
    ]
    statement = insert(table).values(filtered_records)
    update_columns = {
        column.name: statement.excluded[column.name]
        for column in table.columns
        if column.name not in {*conflict_columns, "id", "created_at"}
    }

    statement = statement.on_conflict_do_update(
        index_elements=list(conflict_columns),
        set_=update_columns,
    )
    session.execute(statement)
    return len(records)

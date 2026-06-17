from __future__ import annotations

import json
import math
import uuid
from dataclasses import dataclass
from typing import Any

import pandas as pd

from validators.schemas import EntitySchema, FieldSpec


class SchemaValidationError(ValueError):
    pass


@dataclass(frozen=True)
class SkippedRow:
    row_number: int
    reason: str


@dataclass(frozen=True)
class ValidationResult:
    records: list[dict[str, Any]]
    skipped_rows: list[SkippedRow]
    ignored_columns: list[str]


def validate_dataframe(
    schema: EntitySchema,
    dataframe: pd.DataFrame,
) -> ValidationResult:
    missing_columns = schema.required_columns - set(dataframe.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        msg = f"Missing required columns for {schema.name}: {missing}"
        raise SchemaValidationError(msg)

    ignored_columns = sorted(set(dataframe.columns) - schema.allowed_columns)
    field_specs = {field.name: field for field in schema.fields}
    records: list[dict[str, Any]] = []
    skipped_rows: list[SkippedRow] = []

    for index, row in dataframe.iterrows():
        row_number = int(index) + 2
        try:
            record = _coerce_row(row, field_specs)
        except ValueError as exc:
            skipped_rows.append(SkippedRow(row_number=row_number, reason=str(exc)))
            continue

        records.append(record)

    return ValidationResult(
        records=records,
        skipped_rows=skipped_rows,
        ignored_columns=ignored_columns,
    )


def _coerce_row(
    row: pd.Series,
    field_specs: dict[str, FieldSpec],
) -> dict[str, Any]:
    record: dict[str, Any] = {}

    for field in field_specs.values():
        if field.name not in row:
            continue

        value = row[field.name]
        if _is_empty(value):
            if field.required:
                msg = f"'{field.name}' is required"
                raise ValueError(msg)
            continue

        record[field.name] = _coerce_value(field, value)

    return record


def _coerce_value(field: FieldSpec, value: Any) -> Any:
    if field.field_type == "string":
        coerced = str(value).strip()
        if field.max_length is not None and len(coerced) > field.max_length:
            msg = f"'{field.name}' exceeds max length {field.max_length}"
            raise ValueError(msg)
        return coerced

    if field.field_type == "float":
        return float(value)

    if field.field_type == "integer":
        numeric_value = float(value)
        if not numeric_value.is_integer():
            msg = f"'{field.name}' must be an integer"
            raise ValueError(msg)
        return int(numeric_value)

    if field.field_type == "uuid":
        return uuid.UUID(str(value))

    if field.field_type == "json":
        if isinstance(value, dict | list):
            return value
        if isinstance(value, str):
            return json.loads(value)
        return value

    msg = f"Unsupported field type '{field.field_type}'"
    raise ValueError(msg)


def _is_empty(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, dict | list):
        return False
    if isinstance(value, str):
        return value.strip() == ""
    if isinstance(value, float):
        return math.isnan(value)
    return bool(pd.isna(value))

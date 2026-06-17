import pandas as pd
import pytest
from validators.records import SchemaValidationError, validate_dataframe
from validators.schemas import ENTITY_SCHEMAS


def test_validate_galaxies_skips_invalid_rows_and_ignores_extra_columns() -> None:
    dataframe = pd.DataFrame(
        [
            {
                "name": "Milky Way",
                "slug": "milky-way",
                "galaxy_type": "barred spiral",
                "redshift": "0",
                "unknown": "ignored",
            },
            {
                "name": "Broken Galaxy",
                "slug": "",
                "galaxy_type": "spiral",
            },
        ],
    )

    result = validate_dataframe(ENTITY_SCHEMAS["galaxies"], dataframe)

    assert result.records == [
        {
            "name": "Milky Way",
            "slug": "milky-way",
            "galaxy_type": "barred spiral",
            "redshift": 0.0,
        },
    ]
    assert result.ignored_columns == ["unknown"]
    assert len(result.skipped_rows) == 1
    assert "'slug' is required" in result.skipped_rows[0].reason


def test_validate_missing_required_columns_fails_before_loading() -> None:
    dataframe = pd.DataFrame([{"name": "Sol"}])

    with pytest.raises(SchemaValidationError, match="galaxy_id, slug"):
        validate_dataframe(ENTITY_SCHEMAS["stars"], dataframe)

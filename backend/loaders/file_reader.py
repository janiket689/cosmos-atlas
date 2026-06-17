from pathlib import Path

import pandas as pd


def read_input_file(file_path: Path) -> pd.DataFrame:
    suffix = file_path.suffix.lower()

    if suffix == ".csv":
        return pd.read_csv(file_path)

    if suffix == ".json":
        try:
            return pd.read_json(file_path)
        except ValueError:
            return pd.read_json(file_path, lines=True)

    msg = f"Unsupported file type '{suffix}'. Use CSV or JSON."
    raise ValueError(msg)

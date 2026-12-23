"""Mean IL-6 (pg/mL) by condition for the treatment-response table.

Reads the cleaned silver Parquet table, validates its structure, computes
per-condition summary statistics, and writes a summary CSV to /out.
"""

from pathlib import Path

import pandas as pd

INPUT_PATH = Path("/data/in/12871a4b21c4/treatment_response.silver.iceberg")
OUTPUT_DIR = Path("/out")
OUTPUT_FILE = OUTPUT_DIR / "il6_condition_summary.csv"

REQUIRED_COLUMNS = ["sample", "condition", "il6_pg_ml"]
EXPECTED_CONDITIONS = {"control", "treated"}
VALUE_COLUMN = "il6_pg_ml"
GROUP_COLUMN = "condition"


def load_table(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Input not found: {path}")
    df = pd.read_parquet(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return df


def validate(df: pd.DataFrame) -> None:
    if not pd.api.types.is_numeric_dtype(df[VALUE_COLUMN]):
        raise TypeError(f"{VALUE_COLUMN} must be numeric, got {df[VALUE_COLUMN].dtype}")
    null_counts = df[REQUIRED_COLUMNS].isna().sum()
    if null_counts.any():
        raise ValueError(f"Null values found:\n{null_counts.to_string()}")
    if df["sample"].duplicated().any():
        raise ValueError("Duplicate sample identifiers found")
    observed = set(df[GROUP_COLUMN].unique())
    if observed != EXPECTED_CONDITIONS:
        raise ValueError(f"Unexpected conditions: {sorted(observed)}")


def summarise(df: pd.DataFrame) -> pd.DataFrame:
    summary = (
        df.groupby(GROUP_COLUMN)[VALUE_COLUMN]
        .agg(n="count", mean="mean", sd="std", min="min", max="max")
        .reset_index()
    )
    return summary


def main() -> None:
    df = load_table(INPUT_PATH)
    print(f"rows: {len(df)}, columns: {list(df.columns)}")
    validate(df)

    summary = summarise(df)
    print("per-condition summary (pg/mL):")
    print(summary.to_string(index=False, float_format=lambda x: f"{x:.4f}"))

    means = summary.set_index(GROUP_COLUMN)["mean"]
    counts = summary.set_index(GROUP_COLUMN)["n"]
    for cond in sorted(means.index):
        print(f"{cond} mean_il6_pg_ml = {means[cond]:.4f} (n = {int(counts[cond])})")

    diff = means["treated"] - means["control"]
    ratio = means["treated"] / means["control"]
    print(f"difference treated minus control = {diff:.4f}")
    print(f"ratio treated / control = {ratio:.4f}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    summary.to_csv(OUTPUT_FILE, index=False)
    print(f"wrote: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()

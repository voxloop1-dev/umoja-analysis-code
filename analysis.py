"""Mean of the `value` column per group (A and B) from the cleaned silver table.

Best-practice changes relative to the earlier script:
- explicit input path constant and existence check
- schema validation (required columns, numeric value, no nulls in key columns)
- fails loudly if a requested group is missing instead of a KeyError
- reports n per group alongside the mean
- writes the summary to /out as a CSV so the result is saved with the run
"""
import os
import sys

import pandas as pd

INPUT_PATH = "/data/in/fb221fb2a25b/values (3).silver.iceberg"
OUTPUT_DIR = "/out"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "group_means.csv")
REQUIRED_COLUMNS = ["group", "value"]
TARGET_GROUPS = ["A", "B"]


def load_table(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        sys.exit(f"Input file not found: {path}")
    df = pd.read_parquet(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        sys.exit(f"Missing required columns: {missing}")
    if not pd.api.types.is_numeric_dtype(df["value"]):
        sys.exit("Column 'value' is not numeric")
    null_counts = df[REQUIRED_COLUMNS].isna().sum()
    if null_counts.any():
        sys.exit(f"Null values in required columns:\n{null_counts.to_string()}")
    return df


def group_summary(df: pd.DataFrame, groups: list) -> pd.DataFrame:
    present = set(df["group"].unique())
    absent = [g for g in groups if g not in present]
    if absent:
        sys.exit(f"Requested groups not found in data: {absent}")
    subset = df[df["group"].isin(groups)]
    summary = (
        subset.groupby("group", sort=False)["value"]
        .agg(n="count", mean="mean")
        .reindex(groups)
        .reset_index()
    )
    return summary


def main() -> None:
    df = load_table(INPUT_PATH)
    print(f"Input: {INPUT_PATH}")
    print(f"Rows: {len(df)}, columns: {list(df.columns)}")
    print(f"Groups present: {sorted(df['group'].unique())}")

    summary = group_summary(df, TARGET_GROUPS)
    for _, row in summary.iterrows():
        print(f"group {row['group']}: n={int(row['n'])}, mean value = {row['mean']}")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    summary.to_csv(OUTPUT_FILE, index=False)
    print(f"Saved summary to: {OUTPUT_FILE}")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()

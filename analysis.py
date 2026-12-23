"""Mean of `value` per `group` for the cleaned values table.

Best-practice version of the earlier script:
- explicit input path and expected schema
- validation of columns, dtypes, nulls and group labels before computing
- one groupby computation; every reported number is printed here
- results written to /out as CSV and echoed to stdout
"""
import os
import sys

import pandas as pd

INPUT_PATH = "/data/in/2783317e8f15/values (6).silver.iceberg"
OUTPUT_DIR = "/out"
OUTPUT_CSV = os.path.join(OUTPUT_DIR, "group_means.csv")
EXPECTED_COLUMNS = {"group", "value"}
EXPECTED_GROUPS = {"A", "B"}
DECIMALS = 4


def load_table(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        sys.exit(f"ERROR: input not found: {path}")
    df = pd.read_parquet(path)
    return df


def validate(df: pd.DataFrame) -> None:
    missing = EXPECTED_COLUMNS - set(df.columns)
    if missing:
        sys.exit(f"ERROR: missing columns: {sorted(missing)}")
    if not pd.api.types.is_numeric_dtype(df["value"]):
        sys.exit(f"ERROR: 'value' is not numeric: {df['value'].dtype}")
    n_null = int(df[["group", "value"]].isna().sum().sum())
    print(f"rows={len(df)} columns={list(df.columns)} nulls={n_null}")
    if n_null:
        sys.exit("ERROR: nulls present in group/value")
    observed = set(df["group"].unique())
    print(f"observed groups={sorted(observed)}")
    unexpected = observed - EXPECTED_GROUPS
    if unexpected:
        print(f"WARNING: unexpected groups present: {sorted(unexpected)}")


def compute(df: pd.DataFrame) -> pd.DataFrame:
    summary = (
        df.groupby("group", sort=True)["value"]
        .agg(n="count", mean="mean")
        .reset_index()
    )
    summary["mean_rounded"] = summary["mean"].round(DECIMALS)
    return summary


def main() -> None:
    df = load_table(INPUT_PATH)
    validate(df)
    summary = compute(df)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    summary.to_csv(OUTPUT_CSV, index=False)

    for _, row in summary.iterrows():
        print(
            f"group {row['group']}: n={int(row['n'])} "
            f"mean={row['mean']!r} mean_rounded={row['mean_rounded']:.{DECIMALS}f}"
        )
    print(f"written: {OUTPUT_CSV}")


if __name__ == "__main__":
    main()

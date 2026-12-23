"""Percent of CD3 cells that are CAR-positive, per sample.

Input : Parquet silver table with columns sample, cd3, car_positive, rapamycin.
Output: /out/car_percent_per_sample.csv
"""

import os
import sys

import pandas as pd

INPUT_PATH = "/data/in/8cd7a43ea2ad/car_counts.silver.iceberg"
OUTPUT_PATH = "/out/car_percent_per_sample.csv"
REQUIRED_COLUMNS = ["sample", "cd3", "car_positive", "rapamycin"]
NUMERIC_COLUMNS = ["cd3", "car_positive"]


def load_table(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        sys.exit(f"Input not found: {path}")
    df = pd.read_parquet(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        sys.exit(f"Missing required columns: {missing}")
    return df[REQUIRED_COLUMNS].copy()


def validate(df: pd.DataFrame) -> None:
    if df["sample"].duplicated().any():
        sys.exit("Duplicate sample identifiers found.")
    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="raise")
        if df[col].isna().any():
            sys.exit(f"Null values in numeric column: {col}")
        if (df[col] < 0).any():
            sys.exit(f"Negative counts in column: {col}")
    if (df["cd3"] == 0).any():
        sys.exit("Zero CD3 count would make the percentage undefined.")
    if (df["car_positive"] > df["cd3"]).any():
        sys.exit("car_positive exceeds cd3 for at least one sample.")


def percent_car_of_cd3(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()
    result["percent_car_of_cd3"] = (
        result["car_positive"] / result["cd3"] * 100.0
    ).round(2)
    return result[["sample", "cd3", "car_positive", "rapamycin", "percent_car_of_cd3"]]


def main() -> None:
    raw = load_table(INPUT_PATH)
    print("input shape:", raw.shape)
    print("dtypes:")
    print(raw.dtypes.to_string())

    validate(raw)
    result = percent_car_of_cd3(raw)

    print("per-sample result:")
    print(result.to_string(index=False))

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    result.to_csv(OUTPUT_PATH, index=False)
    print(f"written: {OUTPUT_PATH}")
    print("rows written:", len(result))


if __name__ == "__main__":
    main()

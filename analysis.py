import os
import pandas as pd

IN_PATH = "/data/in/2783317e8f15/values.silver.iceberg"
OUT_DIR = "/out"
OUT_PATH = os.path.join(OUT_DIR, "group_means.csv")
TARGET_GROUPS = ["A", "B"]
EXPECTED_COLUMNS = ["group", "value"]

# Load the full cleaned table (never the gold summary).
df = pd.read_parquet(IN_PATH)

print("input path:", IN_PATH)
print("shape (rows, cols):", df.shape)
print("columns:", list(df.columns))
print("dtypes:")
print(df.dtypes.to_string())

# Validate structure before computing.
missing_cols = [c for c in EXPECTED_COLUMNS if c not in df.columns]
if missing_cols:
    raise SystemExit(f"missing required columns: {missing_cols}")

if not pd.api.types.is_numeric_dtype(df["value"]):
    raise SystemExit("column 'value' is not numeric")

null_counts = df[EXPECTED_COLUMNS].isna().sum()
print("null counts:")
print(null_counts.to_string())

df = df.dropna(subset=EXPECTED_COLUMNS)
print("rows after dropping nulls:", len(df))

present = sorted(df["group"].astype(str).unique().tolist())
print("distinct groups present:", present)
for g in TARGET_GROUPS:
    if g not in present:
        raise SystemExit(f"target group {g} not found in data")

# Per-group summary for the requested groups.
subset = df[df["group"].isin(TARGET_GROUPS)]
summary = (
    subset.groupby("group")["value"]
    .agg(n="count", mean="mean", sd="std", min="min", max="max")
    .reindex(TARGET_GROUPS)
)

# Print every value that will be reported, at full precision and rounded.
for g in TARGET_GROUPS:
    row = summary.loc[g]
    print(f"group {g}: n={int(row['n'])}")
    print(f"group {g}: mean (full precision) = {row['mean']!r}")
    print(f"group {g}: mean (4 dp) = {row['mean']:.4f}")
    print(f"group {g}: mean (2 dp) = {row['mean']:.2f}")
    print(f"group {g}: sd (4 dp) = {row['sd']:.4f}")
    print(f"group {g}: min = {row['min']!r}, max = {row['max']!r}")

diff = summary.loc["B", "mean"] - summary.loc["A", "mean"]
print(f"difference B minus A (4 dp) = {diff:.4f}")

# Save the table for the record.
os.makedirs(OUT_DIR, exist_ok=True)
summary.reset_index().to_csv(OUT_PATH, index=False)
print("saved:", OUT_PATH)
print("saved rows:", len(summary))

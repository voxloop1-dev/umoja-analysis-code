import re
import pandas as pd

SRC = "/data/in/a263f1a016c3/pbmc_toy_counts.silver.iceberg"
OUT = "/out/top_marker_per_cell.csv"
MARKERS = ["CD3D", "CD8A", "MS4A1", "NKG7", "GNLY", "IL7R"]

df = pd.read_parquet(SRC)
print("shape:", df.shape)
print("columns:", list(df.columns))
print("dtypes:")
print(df.dtypes.to_string())

def norm(s):
    return re.sub(r"[^A-Z0-9]", "", str(s).upper())

# Map each marker to the table column with the same letters/digits (e.g. cd3_d -> CD3D)
colmap = {}
for m in MARKERS:
    hits = [c for c in df.columns if norm(c) == norm(m)]
    if len(hits) != 1:
        raise SystemExit(f"could not map marker {m} uniquely; hits={hits}")
    colmap[m] = hits[0]
print("marker column map:", colmap)

id_col = "cell" if "cell" in df.columns else df.columns[0]
mat = df[[colmap[m] for m in MARKERS]].apply(pd.to_numeric, errors="coerce")
if mat.isna().any().any():
    raise SystemExit("non-numeric or missing values in marker columns")
mat.columns = MARKERS
mat.index = df[id_col].astype(str).values

rows = []
for cell, row in mat.iterrows():
    mx = row.max()
    winners = [m for m in MARKERS if row[m] == mx]
    rows.append({
        "cell": cell,
        **{m: int(row[m]) for m in MARKERS},
        "top_marker": ";".join(winners),
        "top_value": int(mx),
        "tie": len(winners) > 1,
    })
res = pd.DataFrame(rows)
print(res.to_string(index=False))
res.to_csv(OUT, index=False)
print("rows written:", len(res))

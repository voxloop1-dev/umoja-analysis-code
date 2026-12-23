import pandas as pd

path = "/data/in/8cd7a43ea2ad/car_counts.silver.iceberg"
df = pd.read_parquet(path)

print("shape:", df.shape)
print("columns:", list(df.columns))
print(df.dtypes.to_string())

df["cd3"] = pd.to_numeric(df["cd3"], errors="raise")
df["car_positive"] = pd.to_numeric(df["car_positive"], errors="raise")
df["pct_car_of_cd3"] = df["car_positive"] / df["cd3"] * 100.0

out = df[["sample", "cd3", "car_positive", "rapamycin", "pct_car_of_cd3"]]
print(out.to_string(index=False))

out.to_csv("/out/car_pct_of_cd3.csv", index=False)
print("written: /out/car_pct_of_cd3.csv")

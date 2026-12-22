import pandas as pd

path = "/data/in/8cd7a43ea2ad/car_counts.silver.iceberg"
df = pd.read_parquet(path)

print("shape:", df.shape)
print("columns:", list(df.columns))
print(df.dtypes.to_string())

df["car_pct_of_cd3"] = df["car_positive"] / df["cd3"] * 100.0

pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

print("all rows (full table with computed column):")
print(df.to_string(index=True))

for i, row in df.iterrows():
    print(
        "row", i,
        "| sample=", row["sample"],
        "| cd3=", row["cd3"],
        "| car_positive=", row["car_positive"],
        "| rapamycin=", row["rapamycin"],
        "| car_pct_of_cd3=", row["car_pct_of_cd3"],
    )

out_cols = ["sample", "cd3", "car_positive", "rapamycin", "car_pct_of_cd3"]
df[out_cols].to_csv("/out/car_pct_of_cd3_per_sample_rows.csv", index=False)
print("written: /out/car_pct_of_cd3_per_sample_rows.csv")
print("rows written:", len(df))

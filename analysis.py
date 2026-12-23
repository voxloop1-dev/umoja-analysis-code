import pandas as pd

path = "/data/in/2783317e8f15/values (5).silver.iceberg"
df = pd.read_parquet(path)

print("shape:", df.shape)
print("columns:", list(df.columns))
print("dtypes:", df.dtypes.to_dict())

means = df.groupby("group")["value"].mean()
counts = df.groupby("group")["value"].count()

for g in ["A", "B"]:
    print(f"group {g}: n={counts.get(g)} mean={means.get(g)}")

print("all group means:")
print(means.to_string())

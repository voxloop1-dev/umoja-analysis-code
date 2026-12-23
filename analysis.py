import pandas as pd

PATH = "/data/in/fb221fb2a25b/values (2).silver.iceberg"

df = pd.read_parquet(PATH)
print("Columns:", list(df.columns))
print("Row count:", len(df))
print("Dtypes:", df.dtypes.to_dict())

means = df.groupby("group")["value"].mean()
counts = df.groupby("group")["value"].count()
sums = df.groupby("group")["value"].sum()
mins = df.groupby("group")["value"].min()
maxs = df.groupby("group")["value"].max()
medians = df.groupby("group")["value"].median()
stds = df.groupby("group")["value"].std()

print("Null values per column:", df.isna().sum().to_dict())
print("Distinct groups:", sorted(df["group"].unique().tolist()))
print("Overall mean of value:", df["value"].mean())
print("Rows per group:")
print(counts.to_string())

print("")
print("=== Detailed summary of value by group ===")
for g in ["A", "B"]:
    print(f"Group {g}:")
    print(f"  Number of rows: {counts.get(g, 0)}")
    print(f"  Values: {df.loc[df['group'] == g, 'value'].tolist()}")
    print(f"  Sum of value: {sums.get(g)}")
    print(f"  Mean of value: {means.get(g)}")
    print(f"  Median of value: {medians.get(g)}")
    print(f"  Minimum value: {mins.get(g)}")
    print(f"  Maximum value: {maxs.get(g)}")
    print(f"  Sample standard deviation: {stds.get(g)}")

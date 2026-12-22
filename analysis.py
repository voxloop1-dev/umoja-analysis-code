import pandas as pd

path = "/data/in/7e3d5f84bd86/treatment_response.csv"
df = pd.read_csv(path)

print("shape:", df.shape)
print("columns:", list(df.columns))
print("dtypes:")
print(df.dtypes.to_string())
print("rows:")
print(df.to_string(index=False))

summary = (
    df.groupby("condition")["il6_pg_ml"]
    .agg(["count", "mean", "median"])
    .reset_index()
)
print("group summary:")
print(summary.to_string(index=False))

for _, row in summary.iterrows():
    print(f"mean il6_pg_ml [{row['condition']}] = {row['mean']:.4f} (n={int(row['count'])})")
    print(f"median il6_pg_ml [{row['condition']}] = {row['median']:.4f} (n={int(row['count'])})")

means = summary.set_index("condition")["mean"]
diff = means["treated"] - means["control"]
print(f"difference treated minus control = {diff:.4f}")

medians = summary.set_index("condition")["median"]
median_diff = medians["treated"] - medians["control"]
print(f"median difference treated minus control = {median_diff:.4f}")

summary.to_csv("/out/il6_group_means_median.csv", index=False)
print("wrote /out/il6_group_means_median.csv")

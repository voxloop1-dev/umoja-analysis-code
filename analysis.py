import pandas as pd

path = "/data/in/7e3d5f84bd86/treatment_response.csv"
df = pd.read_csv(path)

print("shape:", df.shape)
print("columns:", list(df.columns))
print("dtypes:")
print(df.dtypes.to_string())
print("conditions:", sorted(df["condition"].unique().tolist()))

grp = df.groupby("condition")["il6_pg_ml"].agg(["count", "mean"])
for cond in ["control", "treated"]:
    n = int(grp.loc[cond, "count"])
    m = float(grp.loc[cond, "mean"])
    print(f"{cond} n={n} mean_il6_pg_ml={m:.4f}")

diff = float(grp.loc["treated", "mean"]) - float(grp.loc["control", "mean"])
print(f"treated_minus_control_pg_ml={diff:.4f}")

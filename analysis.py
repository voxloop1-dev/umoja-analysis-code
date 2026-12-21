import pandas as pd

path = "/data/in/7e3d5f84bd86/treatment_response.csv"
df = pd.read_csv(path)

print("columns:", list(df.columns))
print("rows:", df.shape[0])

summary = df.groupby("condition")["il6_pg_ml"].agg(["count", "mean"])
for cond in summary.index:
    print(f"{cond} n={int(summary.loc[cond, 'count'])} mean_il6_pg_ml={summary.loc[cond, 'mean']:.4f}")

control_mean = summary.loc["control", "mean"]
treated_mean = summary.loc["treated", "mean"]
print(f"control_mean_il6_pg_ml={control_mean:.4f}")
print(f"treated_mean_il6_pg_ml={treated_mean:.4f}")
print(f"treated_minus_control_pg_ml={treated_mean - control_mean:.4f}")

import os
os.makedirs("/out", exist_ok=True)
summary.to_csv("/out/il6_group_means.csv")
print("saved=/out/il6_group_means.csv")

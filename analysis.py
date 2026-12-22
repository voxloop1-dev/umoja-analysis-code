import pandas as pd

path = "/data/in/7e3d5f84bd86/treatment_response.csv"
df = pd.read_csv(path)

print("shape:", df.shape)
print("columns:", list(df.columns))
print("dtypes:")
print(df.dtypes.to_string())
print("rows:")
print(df.to_string(index=False))

grouped = df.groupby("condition")["il6_pg_ml"].agg(["mean", "count"])
print("group summary:")
print(grouped.to_string())

ctrl = grouped.loc["control", "mean"]
trt = grouped.loc["treated", "mean"]
print("control_mean_il6_pg_ml:", round(float(ctrl), 4))
print("treated_mean_il6_pg_ml:", round(float(trt), 4))
print("treated_minus_control:", round(float(trt - ctrl), 4))

import os
os.makedirs("/out", exist_ok=True)
grouped.to_csv("/out/il6_group_means.csv")
print("wrote /out/il6_group_means.csv")

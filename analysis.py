import pandas as pd

path = "/data/in/7e3d5f84bd86/treatment_response.csv"
df = pd.read_csv(path)

print("shape:", df.shape)
print("columns:", list(df.columns))
print(df.to_string(index=False))

for cond in ["control", "treated"]:
    sub = df[df["condition"] == cond]
    ids = ",".join(sub["sample"].astype(str).tolist())
    print(f"{cond}_samples: {ids}")
    print(f"{cond}_n: {len(sub)}")
    print(f"{cond}_mean_il6_pg_ml: {sub['il6_pg_ml'].mean():.4f}")

control_mean = df.loc[df["condition"] == "control", "il6_pg_ml"].mean()
treated_mean = df.loc[df["condition"] == "treated", "il6_pg_ml"].mean()
print(f"treated_minus_control_il6_pg_ml: {treated_mean - control_mean:.4f}")

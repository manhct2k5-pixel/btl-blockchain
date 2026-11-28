import pandas as pd
from pathlib import Path

folder = Path("data/processed")
d = pd.read_csv(folder / "votes_binary_completed_candidate.csv")

# Kiem tra du lieu
checks = {
    "Missing VP": int(d["Total VP"].isna().sum()),
    "Invalid VP": int((d["Total VP"] <= 0).sum()),
    "Missing Threshold": int(d["Threshold"].isna().sum()),
    "Duplicate votes": int(d.duplicated(["Snapshot ID", "Member"]).sum()),
    "Invalid choices": int((~d["choice_clean"].isin(["yes", "no"])).sum()),
    "Active proposals": int((d["Status"] == "active").sum())
}

print("=== DATA VALIDATION ===")
for name, count in checks.items():
    print(f"{name}: {count}")

if any(checks.values()):
    raise ValueError("Data validation failed. No final file created.")

# Sap xep va xuat du lieu
d = d.sort_values(["Snapshot ID", "Member"])
d.to_csv(folder / "votes_binary_final.csv", index=False)

# Tao bao cao
summary = pd.DataFrame([
    {"Metric": "Total votes", "Value": len(d)},
    {"Metric": "Total proposals", "Value": d["Snapshot ID"].nunique()},
    {"Metric": "Unique wallets", "Value": d["Member"].nunique()},
    {"Metric": "Yes votes", "Value": (d["choice_clean"] == "yes").sum()},
    {"Metric": "No votes", "Value": (d["choice_clean"] == "no").sum()}
])

summary.to_csv(folder / "data_validation_summary.csv", index=False)

print("\n=== FINAL DATASET ===")
print(summary.to_string(index=False))
print("\nCreated:")
print("data/processed/votes_binary_final.csv")
print("data/processed/data_validation_summary.csv")

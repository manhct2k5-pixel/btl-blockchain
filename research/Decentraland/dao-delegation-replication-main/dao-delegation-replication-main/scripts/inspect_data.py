from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

votes = pd.read_csv(RAW / "votes.csv", low_memory=False)
proposals = pd.read_csv(RAW / "proposals.csv", low_memory=False)

print("\n========== VOTES ==========")
print("So dong:", len(votes))
print("So cot:", len(votes.columns))

print("\nDanh sach cot:")
for col in votes.columns:
    print("-", col)

print("\n5 dong dau tien:")
print(votes.head(5).to_string(index=False))

print("\n========== PROPOSALS ==========")
print("So dong:", len(proposals))
print("So cot:", len(proposals.columns))

print("\nDanh sach cot:")
for col in proposals.columns:
    print("-", col)

print("\n5 dong dau tien:")
print(proposals.head(5).to_string(index=False))

print("\n========== KIEM TRA ==========")

for col in ["Member", "Snapshot ID", "Choice", "Total VP"]:
    if col in votes.columns:
        print(f"{col}: {votes[col].isna().sum()} gia tri thieu")

if "Choice" in votes.columns:
    print("\nCac lua chon bo phieu:")
    print(votes["Choice"].value_counts(dropna=False).head(20))

if "Type" in proposals.columns:
    print("\nCac loai de xuat:")
    print(proposals["Type"].value_counts(dropna=False))

if "Status" in proposals.columns:
    print("\nTrang thai de xuat:")
    print(proposals["Status"].value_counts(dropna=False))

print("\nHOAN THANH!")

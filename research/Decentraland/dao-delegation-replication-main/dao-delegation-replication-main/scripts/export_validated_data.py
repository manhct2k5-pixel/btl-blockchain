import pandas as pd
from pathlib import Path

out = Path("data/processed")
out.mkdir(parents=True, exist_ok=True)

v = pd.read_csv("data/raw/votes.csv")
p = pd.read_csv("data/raw/proposals.csv")

m = v.merge(
    p[["Snapshot ID", "Proposal ID", "Type", "Status", "Threshold"]],
    on="Snapshot ID",
    how="left",
    indicator=True,
    validate="many_to_one"
)

matched = m[m["_merge"] == "both"].drop(columns="_merge")
unmatched = m[m["_merge"] == "left_only"].drop(columns="_merge")

matched.to_csv(out / "votes_joined_validated.csv", index=False)
unmatched.to_csv(out / "votes_unmatched.csv", index=False)

print("Phieu ghep thanh cong:", len(matched))
print("Phieu chua ghep:", len(unmatched))
print("De xuat da ghep:", matched["Snapshot ID"].nunique())
print("Da xuat 2 file vao data/processed/")

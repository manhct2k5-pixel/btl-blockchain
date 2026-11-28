import pandas as pd

d = pd.read_csv("data/processed/votes_joined_validated.csv")
d["choice_clean"] = d["Choice"].astype(str).str.strip().str.lower()

g = d.groupby("Snapshot ID")["choice_clean"].agg(
    lambda x: set(x)
)

ids = g[g.apply(
    lambda x: bool(x) and x.issubset({"yes", "no"})
)].index

binary = d[d["Snapshot ID"].isin(ids)].copy()

binary.to_csv(
    "data/processed/votes_binary_candidate.csv",
    index=False
)

print("De xuat Yes/No so bo:", binary["Snapshot ID"].nunique())
print("So phieu:", len(binary))
print("De xuat dang active:",
      binary.loc[binary["Status"] == "active", "Snapshot ID"].nunique())
print("Da xuat votes_binary_candidate.csv")

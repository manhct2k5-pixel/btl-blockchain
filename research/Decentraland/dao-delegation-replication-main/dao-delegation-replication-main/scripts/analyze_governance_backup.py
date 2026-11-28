from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "processed"
FIG = ROOT / "output" / "figures"
FIG.mkdir(parents=True, exist_ok=True)

print("=== 1. DOC DU LIEU SACH ===")
clean = pd.read_csv(OUT / "votes_clean.csv", low_memory=False)
binary = pd.read_csv(OUT / "votes_binary.csv", low_memory=False)

print("Votes clean:", len(clean))
print("Votes binary:", len(binary))

# Kiem tra cac cot bat buoc
required = {"proposal_id", "voter", "choice", "vp"}
for name, df in [("clean", clean), ("binary", binary)]:
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"{name} thieu cot: {missing}")

# Khong tinh cac dong khong hop le
clean["vp"] = pd.to_numeric(clean["vp"], errors="coerce")
binary["vp"] = pd.to_numeric(binary["vp"], errors="coerce")
clean = clean[clean["vp"] > 0].copy()
binary = binary[binary["vp"] > 0].copy()

print("\n=== 2. PHAN TICH TAP TRUNG VP ===")

concentration = []

for pid, g in clean.groupby("proposal_id"):
    # Tong VP cua moi vi trong de xuat
    wallet_vp = (
        g.groupby("voter")["vp"]
        .sum()
        .sort_values(ascending=False)
    )

    total = wallet_vp.sum()
    n = len(wallet_vp)

    if total <= 0 or n == 0:
        continue

    shares = wallet_vp / total

    concentration.append({
        "proposal_id": pid,
        "proposal_title": g["proposal_title"].iloc[0],
        "proposal_type": g["proposal_type"].iloc[0],
        "voters": n,
        "total_vp": total,
        "top1_wallet": wallet_vp.index[0],
        "top1_share": shares.iloc[0],
        "top5_share": shares.head(5).sum(),
        "top10_share": shares.head(10).sum(),
        "hhi": (shares ** 2).sum()
    })

conc = pd.DataFrame(concentration)
conc.to_csv(
    OUT / "concentration_analysis.csv",
    index=False, encoding="utf-8-sig"
)

print("De xuat phan tich:", len(conc))
print("Top 1 trung binh:",
      round(conc["top1_share"].mean() * 100, 2), "%")
print("Top 5 trung binh:",
      round(conc["top5_share"].mean() * 100, 2), "%")
print("Top 10 trung binh:",
      round(conc["top10_share"].mean() * 100, 2), "%")

print("\n=== 3. MO PHONG YES/NO ===")

binary["choice"] = (
    binary["choice"].astype(str).str.strip().str.lower()
)
binary = binary[binary["choice"].isin(["yes", "no"])].copy()

def majority(yes, no):
    if np.isclose(yes, no, rtol=1e-12, atol=1e-9):
        return "Tie"
    return "Yes" if yes > no else "No"

simulations = []

for pid, g in binary.groupby("proposal_id"):
    g = g.copy()

    # Kich ban 1: VP thuc te
    yes_actual = g.loc[g["choice"] == "yes", "vp"].sum()
    no_actual = g.loc[g["choice"] == "no", "vp"].sum()
    actual = majority(yes_actual, no_actual)

    # Kich ban 2: Loai vi co VP lon nhat
    largest_wallet = (
        g.groupby("voter")["vp"].sum().idxmax()
    )
    without_top = g[g["voter"] != largest_wallet]

    yes_without = without_top.loc[
        without_top["choice"] == "yes", "vp"
    ].sum()
    no_without = without_top.loc[
        without_top["choice"] == "no", "vp"
    ].sum()
    result_without = majority(yes_without, no_without)

    # Kich ban 3: Trong so can bac hai VP
    g["sqrt_vp"] = np.sqrt(g["vp"])
    yes_sqrt = g.loc[
        g["choice"] == "yes", "sqrt_vp"
    ].sum()
    no_sqrt = g.loc[
        g["choice"] == "no", "sqrt_vp"
    ].sum()
    result_sqrt = majority(yes_sqrt, no_sqrt)

    simulations.append({
        "proposal_id": pid,
        "voters": g["voter"].nunique(),
        "yes_vp": yes_actual,
        "no_vp": no_actual,
        "actual_majority": actual,
        "without_top_majority": result_without,
        "sqrt_majority": result_sqrt,
        "changed_without_top": actual != result_without,
        "changed_sqrt": actual != result_sqrt
    })

sim = pd.DataFrame(simulations)
sim.to_csv(
    OUT / "simulation_results.csv",
    index=False, encoding="utf-8-sig"
)

print("De xuat Yes/No:", len(sim))
print("Doi ben da so khi bo vi lon nhat:",
      sim["changed_without_top"].sum())
print("Doi ben da so voi sqrt VP:",
      sim["changed_sqrt"].sum())

print("\n=== 4. VE BIEU DO ===")

plt.figure(figsize=(9, 5))
plt.hist(conc["top1_share"] * 100, bins=20, edgecolor="black")
plt.xlabel("Ty le VP cua vi lon nhat (%)")
plt.ylabel("So de xuat")
plt.title("Decentraland DAO - Tap trung quyen bieu quyet")
plt.tight_layout()
plt.savefig(FIG / "top1_concentration.png", dpi=160)
plt.close()

summary = pd.DataFrame({
    "Scenario": ["Without top wallet", "Square root VP"],
    "Changed": [
        int(sim["changed_without_top"].sum()),
        int(sim["changed_sqrt"].sum())
    ]
})

plt.figure(figsize=(8, 5))
plt.bar(summary["Scenario"], summary["Changed"])
plt.ylabel("So de xuat doi ben da so")
plt.title("Ket qua mo phong - Yes/No")
plt.tight_layout()
plt.savefig(FIG / "simulation_comparison.png", dpi=160)
plt.close()

print("\n=== HOAN THANH ===")
print("Saved: data/processed/concentration_analysis.csv")
print("Saved: data/processed/simulation_results.csv")
print("Saved: output/figures/top1_concentration.png")
print("Saved: output/figures/simulation_comparison.png")

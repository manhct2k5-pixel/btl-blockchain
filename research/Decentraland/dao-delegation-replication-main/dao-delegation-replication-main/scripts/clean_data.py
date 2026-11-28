from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)

print("=== 1. DOC DU LIEU ===")

votes = pd.read_csv(RAW / "votes.csv", low_memory=False)
proposals = pd.read_csv(RAW / "proposals.csv", low_memory=False)

print("Votes goc:", len(votes))
print("Proposals goc:", len(proposals))

# Chuẩn hóa khóa ghép bảng
for table in (votes, proposals):
    table["Snapshot ID"] = (
        table["Snapshot ID"].astype("string").str.strip()
    )

# Chuẩn hóa địa chỉ ví
votes["voter"] = (
    votes["Member"].astype("string").str.strip().str.lower()
)

# Chuẩn hóa lựa chọn, nhưng vẫn giữ cột gốc
votes["choice"] = (
    votes["Choice"].astype("string").str.strip().str.lower()
)

# Chuyển VP sang số
votes["vp"] = pd.to_numeric(
    votes["Total VP"], errors="coerce"
)
votes["delegated_vp"] = pd.to_numeric(
    votes["Delegated VP"], errors="coerce"
)

# Chuyển thời gian
votes["created"] = pd.to_datetime(
    votes["Created"], errors="coerce", utc=True
)

print("\n=== 2. KIEM TRA PROPOSALS ===")

# Lưu các đề xuất có Snapshot ID trùng
duplicate_props = proposals[
    proposals.duplicated("Snapshot ID", keep=False)
].copy()

duplicate_props.to_csv(
    OUT / "duplicate_proposals.csv",
    index=False, encoding="utf-8-sig"
)

print("Dong proposal trung ID:", len(duplicate_props))

# Chỉ sử dụng các ID có đúng một bản ghi
unique_ids = proposals["Snapshot ID"].value_counts()
valid_ids = unique_ids[unique_ids == 1].index

props = proposals[
    proposals["Snapshot ID"].isin(valid_ids)
].copy()

# Đổi tên để không nhầm với cột của votes
props = props.rename(columns={
    "Proposal ID": "proposal_id",
    "Title": "proposal_title",
    "Type": "proposal_type",
    "Status": "status",
    "Threshold": "threshold",
    "Started": "started",
    "Ended": "ended"
})

selected = [
    "Snapshot ID", "proposal_id", "proposal_title",
    "proposal_type", "status", "threshold",
    "started", "ended"
]
props = props[selected]

print("\n=== 3. GHEP HAI BANG ===")

df = votes.merge(
    props,
    on="Snapshot ID",
    how="left",
    validate="many_to_one",
    indicator=True
)

unmatched = df[df["_merge"] != "both"].copy()
unmatched.to_csv(
    OUT / "unmatched_votes.csv",
    index=False, encoding="utf-8-sig"
)

print("Phieu khong ghep duoc:", len(unmatched))

df = df[df["_merge"] == "both"].copy()
df = df.drop(columns=["_merge"])

print("\n=== 4. LOC DE XUAT ===")

df["status"] = (
    df["status"].astype("string").str.strip().str.lower()
)

# Chỉ giữ các trạng thái kết thúc đã thấy trong dữ liệu
closed_statuses = [
    "rejected", "passed", "enacted", "finished"
]

df = df[df["status"].isin(closed_statuses)].copy()

print("Phieu thuoc de xuat da ket thuc:", len(df))

print("\n=== 5. KIEM TRA VP ===")

invalid_vp = df[
    df["vp"].isna() | (df["vp"] <= 0)
].copy()

invalid_vp.to_csv(
    OUT / "invalid_vp.csv",
    index=False, encoding="utf-8-sig"
)

print("Phieu VP khong hop le:", len(invalid_vp))

df = df[df["vp"].notna() & (df["vp"] > 0)].copy()

# Cần có ví và thời gian bỏ phiếu
invalid_identity = df[
    df["voter"].isna() |
    (df["voter"] == "") |
    df["created"].isna()
].copy()

invalid_identity.to_csv(
    OUT / "invalid_identity.csv",
    index=False, encoding="utf-8-sig"
)

df = df.drop(invalid_identity.index)

print("\n=== 6. KIEM TRA PHIEU TRUNG ===")

duplicate_mask = df.duplicated(
    ["Snapshot ID", "voter"], keep=False
)

duplicate_votes = df[duplicate_mask].copy()
duplicate_votes.to_csv(
    OUT / "duplicate_votes.csv",
    index=False, encoding="utf-8-sig"
)

print("Dong thuoc nhom trung:", len(duplicate_votes))

# Chưa biết quy tắc xử lý phiếu thay đổi:
# tạm cách ly tất cả các nhóm trùng
df = df[~duplicate_mask].copy()

print("\n=== 7. LUU DU LIEU SACH ===")

df["proposal_id"] = df["Snapshot ID"]

clean_columns = [
    "proposal_id", "voter", "choice", "vp",
    "delegated_vp", "created",
    "proposal_title", "proposal_type",
    "threshold", "status"
]

clean = df[clean_columns].copy()

clean.to_csv(
    OUT / "votes_clean.csv",
    index=False, encoding="utf-8-sig"
)

print("So phieu clean:", len(clean))
print("So de xuat clean:", clean["proposal_id"].nunique())
print("So vi duy nhat:", clean["voter"].nunique())

print("\n=== 8. TAO TAP YES/NO ===")

# Chỉ chấp nhận các đề xuất mà tất cả lựa chọn
# quan sát được đều là yes/no.
# Không ép các câu dài thành Yes/No.
choice_sets = df.groupby("Snapshot ID")["choice"].agg(
    lambda x: set(x.dropna())
)

binary_ids = choice_sets[
    choice_sets.apply(
        lambda s: bool(s) and s.issubset({"yes", "no"})
    )
].index

binary = clean[
    clean["proposal_id"].isin(binary_ids)
].copy()

binary.to_csv(
    OUT / "votes_binary.csv",
    index=False, encoding="utf-8-sig"
)

print("Phieu Yes/No:", len(binary))
print("De xuat Yes/No:", binary["proposal_id"].nunique())

print("\n=== 9. BAO CAO ===")

report = pd.DataFrame([
    ["votes_raw", len(votes)],
    ["proposals_raw", len(proposals)],
    ["unmatched_votes", len(unmatched)],
    ["duplicate_proposal_rows", len(duplicate_props)],
    ["invalid_vp", len(invalid_vp)],
    ["invalid_identity", len(invalid_identity)],
    ["duplicate_vote_rows", len(duplicate_votes)],
    ["votes_clean", len(clean)],
    ["proposals_clean", clean["proposal_id"].nunique()],
    ["votes_binary", len(binary)],
    ["proposals_binary", binary["proposal_id"].nunique()]
], columns=["metric", "value"])

report.to_csv(
    OUT / "cleaning_report.csv",
    index=False, encoding="utf-8-sig"
)

print(report.to_string(index=False))
print("\nHOAN THANH LAM SACH DU LIEU!")

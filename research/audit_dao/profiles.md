# Hồ sơ dữ liệu được kiểm tra

Đếm dòng theo bản ghi CSV đã phân tích, không phải dòng văn bản; dòng dữ liệu 1 tương ứng bản ghi đầu tiên sau tiêu đề. Kiểu là kiểu pandas suy luận. Trùng toàn dòng tính số dòng dư sau lần xuất hiện đầu. Không mặc định dòng đọc được là dòng hợp lệ cho nghiên cứu.

## data/processed/cleaning_report.csv

11 bản ghi; 2 cột; 243 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| metric | str | 0 | 11 |  |
| value | int64 | 0 | 8 | 0 … 53533 |

## data/processed/concentration_analysis.csv

1667 bản ghi; 10 cột; 422980 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| proposal_id | str | 0 | 1667 |  |
| proposal_title | str | 0 | 1512 |  |
| proposal_type | str | 0 | 8 |  |
| voters | int64 | 0 | 125 | 1 … 198 |
| total_vp | float64 | 0 | 1660 | 355.6754161097855 … 20950795.02843875 |
| top1_wallet | str | 0 | 156 |  |
| top1_share | float64 | 0 | 1659 | 0.0957033461700445 … 1.0 |
| top5_share | float64 | 0 | 1618 | 0.3819581143010551 … 1.0000000000000002 |
| top10_share | float64 | 0 | 1407 | 0.6412432969591018 … 1.0000000000000002 |
| hhi | float64 | 0 | 1659 | 0.0587730349136823 … 1.0 |

## data/processed/data_validation_summary.csv

5 bản ghi; 2 cột; 109 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Metric | str | 0 | 5 |  |
| Value | int64 | 0 | 5 | 1165 … 37713 |

## data/processed/duplicate_proposals.csv

0 bản ghi; 16 cột; 142 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Proposal ID | object | 0 | 0 |  |
| Snapshot ID | object | 0 | 0 |  |
| Author | object | 0 | 0 |  |
| Type | object | 0 | 0 |  |
| Title | object | 0 | 0 |  |
| Started | object | 0 | 0 |  |
| Ended | object | 0 | 0 |  |
| Threshold | object | 0 | 0 |  |
| Status | object | 0 | 0 |  |
| Forum Topic | object | 0 | 0 |  |
| Total VP | object | 0 | 0 |  |
| MANA VP | object | 0 | 0 |  |
| LAND VP | object | 0 | 0 |  |
| NAMES VP | object | 0 | 0 |  |
| DELEGATED VP | object | 0 | 0 |  |
| Votes | object | 0 | 0 |  |

## data/processed/duplicate_votes.csv

0 bản ghi; 26 cột; 256 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Member | object | 0 | 0 |  |
| Snapshot ID | object | 0 | 0 |  |
| Created | object | 0 | 0 |  |
| Proposal Title | object | 0 | 0 |  |
| Choice # | object | 0 | 0 |  |
| Choice | object | 0 | 0 |  |
| Vote Weight | object | 0 | 0 |  |
| Total VP | object | 0 | 0 |  |
| MANA VP | object | 0 | 0 |  |
| Names VP | object | 0 | 0 |  |
| LAND VP | object | 0 | 0 |  |
| Delegated VP | object | 0 | 0 |  |
| L1 Wearables VP | object | 0 | 0 |  |
| Rental VP | object | 0 | 0 |  |
| voter | object | 0 | 0 |  |
| choice | object | 0 | 0 |  |
| vp | object | 0 | 0 |  |
| delegated_vp | object | 0 | 0 |  |
| created | object | 0 | 0 |  |
| proposal_id | object | 0 | 0 |  |
| proposal_title | object | 0 | 0 |  |
| proposal_type | object | 0 | 0 |  |
| status | object | 0 | 0 |  |
| threshold | object | 0 | 0 |  |
| started | object | 0 | 0 |  |
| ended | object | 0 | 0 |  |

## data/processed/invalid_identity.csv

0 bản ghi; 26 cột; 256 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Member | object | 0 | 0 |  |
| Snapshot ID | object | 0 | 0 |  |
| Created | object | 0 | 0 |  |
| Proposal Title | object | 0 | 0 |  |
| Choice # | object | 0 | 0 |  |
| Choice | object | 0 | 0 |  |
| Vote Weight | object | 0 | 0 |  |
| Total VP | object | 0 | 0 |  |
| MANA VP | object | 0 | 0 |  |
| Names VP | object | 0 | 0 |  |
| LAND VP | object | 0 | 0 |  |
| Delegated VP | object | 0 | 0 |  |
| L1 Wearables VP | object | 0 | 0 |  |
| Rental VP | object | 0 | 0 |  |
| voter | object | 0 | 0 |  |
| choice | object | 0 | 0 |  |
| vp | object | 0 | 0 |  |
| delegated_vp | object | 0 | 0 |  |
| created | object | 0 | 0 |  |
| proposal_id | object | 0 | 0 |  |
| proposal_title | object | 0 | 0 |  |
| proposal_type | object | 0 | 0 |  |
| status | object | 0 | 0 |  |
| threshold | object | 0 | 0 |  |
| started | object | 0 | 0 |  |
| ended | object | 0 | 0 |  |

## data/processed/invalid_vp.csv

0 bản ghi; 26 cột; 256 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Member | object | 0 | 0 |  |
| Snapshot ID | object | 0 | 0 |  |
| Created | object | 0 | 0 |  |
| Proposal Title | object | 0 | 0 |  |
| Choice # | object | 0 | 0 |  |
| Choice | object | 0 | 0 |  |
| Vote Weight | object | 0 | 0 |  |
| Total VP | object | 0 | 0 |  |
| MANA VP | object | 0 | 0 |  |
| Names VP | object | 0 | 0 |  |
| LAND VP | object | 0 | 0 |  |
| Delegated VP | object | 0 | 0 |  |
| L1 Wearables VP | object | 0 | 0 |  |
| Rental VP | object | 0 | 0 |  |
| voter | object | 0 | 0 |  |
| choice | object | 0 | 0 |  |
| vp | object | 0 | 0 |  |
| delegated_vp | object | 0 | 0 |  |
| created | object | 0 | 0 |  |
| proposal_id | object | 0 | 0 |  |
| proposal_title | object | 0 | 0 |  |
| proposal_type | object | 0 | 0 |  |
| status | object | 0 | 0 |  |
| threshold | object | 0 | 0 |  |
| started | object | 0 | 0 |  |
| ended | object | 0 | 0 |  |

## data/processed/simulation_results.csv

1166 bản ghi; 9 cột; 130896 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| proposal_id | str | 0 | 1166 |  |
| voters | int64 | 0 | 119 | 1 … 198 |
| yes_vp | float64 | 0 | 1089 | 0.0 … 14665202.291835912 |
| no_vp | float64 | 0 | 881 | 0.0 … 12799978.38206664 |
| actual_majority | str | 0 | 2 |  |
| without_top_majority | str | 0 | 3 |  |
| sqrt_majority | str | 0 | 2 |  |
| changed_without_top | bool | 0 | 2 | False … True |
| changed_sqrt | bool | 0 | 2 | False … True |

## data/processed/unmatched_votes.csv

631 bản ghi; 27 cột; 215835 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Member | str | 0 | 283 |  |
| Snapshot ID | str | 0 | 129 |  |
| Created | str | 0 | 631 | 2021-05-29 11:01:16+00:00 … 2023-04-24 20:23:32+00:00; không phân tích được: 0 |
| Proposal Title | str | 0 | 87 |  |
| Choice # | int64 | 0 | 4 | 1 … 4 |
| Choice | str | 0 | 24 |  |
| Vote Weight | float64 | 0 | 575 | 0.0001739596210415 … 100.0 |
| Total VP | float64 | 0 | 301 | 5.00554336 … 2026000.0 |
| MANA VP | float64 | 0 | 270 | 0.0 … 43200.42100001 |
| Names VP | int64 | 0 | 29 | 0 … 150700 |
| LAND VP | int64 | 0 | 27 | 0 … 2026000 |
| Delegated VP | float64 | 0 | 33 | 0.0 … 749034.5018657064 |
| L1 Wearables VP | int64 | 0 | 20 | 0 … 14547 |
| Rental VP | int64 | 0 | 1 | 0 … 0 |
| voter | str | 0 | 283 |  |
| choice | str | 0 | 18 |  |
| vp | float64 | 0 | 301 | 5.00554336 … 2026000.0 |
| delegated_vp | float64 | 0 | 33 | 0.0 … 749034.5018657064 |
| created | str | 0 | 631 | 2021-05-29 11:01:16+00:00 … 2023-04-24 20:23:32+00:00; không phân tích được: 0 |
| proposal_id | float64 | 631 | 0 |  |
| proposal_title | float64 | 631 | 0 |  |
| proposal_type | float64 | 631 | 0 |  |
| status | float64 | 631 | 0 |  |
| threshold | float64 | 631 | 0 |  |
| started | float64 | 631 | 0 |  |
| ended | float64 | 631 | 0 |  |
| _merge | str | 0 | 1 |  |

## data/processed/votes_binary.csv

37752 bản ghi; 10 cột; 8603546 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| proposal_id | str | 0 | 1166 |  |
| voter | str | 0 | 3687 |  |
| choice | str | 2 | 2 |  |
| vp | float64 | 0 | 12706 | 5.000000229590721 … 14087309.847222222 |
| delegated_vp | float64 | 0 | 1524 | 0.0 … 4002000.0 |
| created | str | 0 | 37724 | 2021-05-24 15:29:29+00:00 … 2023-04-27 18:55:00+00:00; không phân tích được: 0 |
| proposal_title | str | 0 | 1040 |  |
| proposal_type | str | 0 | 8 |  |
| threshold | float64 | 0 | 16 | 0.0 … 9116000.0 |
| status | str | 0 | 3 |  |

## data/processed/votes_binary_candidate.csv

38088 bản ghi; 19 cột; 11988172 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Member | str | 0 | 3707 |  |
| Snapshot ID | str | 0 | 1175 |  |
| Created | str | 0 | 38059 | 2021-05-24 15:29:29+00:00 … 2023-04-30 09:09:01+00:00; không phân tích được: 0 |
| Proposal Title | str | 0 | 1049 |  |
| Choice # | int64 | 0 | 2 | 1 … 2 |
| Choice | str | 0 | 10 |  |
| Vote Weight | float64 | 0 | 36715 | 2.9327146475589533e-05 … 100.0 |
| Total VP | float64 | 0 | 12854 | 5.000000229590721 … 14087309.847222222 |
| MANA VP | float64 | 0 | 11526 | 0.0 … 8854693.0 |
| Names VP | int64 | 0 | 301 | 0 … 210500 |
| LAND VP | int64 | 0 | 177 | 0 … 7096000 |
| Delegated VP | float64 | 0 | 1551 | 0.0 … 4002000.0 |
| L1 Wearables VP | int64 | 0 | 146 | 0 … 63083 |
| Rental VP | int64 | 0 | 13 | 0 … 144000 |
| Proposal ID | str | 0 | 1175 |  |
| Type | str | 0 | 8 |  |
| Status | str | 0 | 4 |  |
| Threshold | float64 | 0 | 18 | 0.0 … 9116000.0 |
| choice_clean | str | 0 | 2 |  |

## data/processed/votes_binary_completed_candidate.csv

37713 bản ghi; 19 cột; 11863670 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Member | str | 0 | 3685 |  |
| Snapshot ID | str | 0 | 1165 |  |
| Created | str | 0 | 37685 | 2021-05-24 15:29:29+00:00 … 2023-04-27 18:55:00+00:00; không phân tích được: 0 |
| Proposal Title | str | 0 | 1039 |  |
| Choice # | int64 | 0 | 2 | 1 … 2 |
| Choice | str | 0 | 10 |  |
| Vote Weight | float64 | 0 | 36355 | 2.9327146475589533e-05 … 100.0 |
| Total VP | float64 | 0 | 12698 | 5.000000229590721 … 14087309.847222222 |
| MANA VP | float64 | 0 | 11392 | 0.0 … 8854693.0 |
| Names VP | int64 | 0 | 299 | 0 … 210500 |
| LAND VP | int64 | 0 | 173 | 0 … 7096000 |
| Delegated VP | float64 | 0 | 1524 | 0.0 … 4002000.0 |
| L1 Wearables VP | int64 | 0 | 146 | 0 … 63083 |
| Rental VP | int64 | 0 | 12 | 0 … 144000 |
| Proposal ID | str | 0 | 1165 |  |
| Type | str | 0 | 8 |  |
| Status | str | 0 | 3 |  |
| Threshold | float64 | 0 | 16 | 0.0 … 9116000.0 |
| choice_clean | str | 0 | 2 |  |

## data/processed/votes_binary_final.csv

37713 bản ghi; 19 cột; 11863670 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Member | str | 0 | 3685 |  |
| Snapshot ID | str | 0 | 1165 |  |
| Created | str | 0 | 37685 | 2021-05-24 15:29:29+00:00 … 2023-04-27 18:55:00+00:00; không phân tích được: 0 |
| Proposal Title | str | 0 | 1039 |  |
| Choice # | int64 | 0 | 2 | 1 … 2 |
| Choice | str | 0 | 10 |  |
| Vote Weight | float64 | 0 | 36355 | 2.9327146475589533e-05 … 100.0 |
| Total VP | float64 | 0 | 12698 | 5.000000229590721 … 14087309.847222222 |
| MANA VP | float64 | 0 | 11392 | 0.0 … 8854693.0 |
| Names VP | int64 | 0 | 299 | 0 … 210500 |
| LAND VP | int64 | 0 | 173 | 0 … 7096000 |
| Delegated VP | float64 | 0 | 1524 | 0.0 … 4002000.0 |
| L1 Wearables VP | int64 | 0 | 146 | 0 … 63083 |
| Rental VP | int64 | 0 | 12 | 0 … 144000 |
| Proposal ID | str | 0 | 1165 |  |
| Type | str | 0 | 8 |  |
| Status | str | 0 | 3 |  |
| Threshold | float64 | 0 | 16 | 0.0 … 9116000.0 |
| choice_clean | str | 0 | 2 |  |

## data/processed/votes_clean.csv

52239 bản ghi; 10 cột; 12325341 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| proposal_id | str | 0 | 1667 |  |
| voter | str | 0 | 4099 |  |
| choice | str | 3 | 598 |  |
| vp | float64 | 0 | 15066 | 5.000000229590721 … 14087309.847222222 |
| delegated_vp | float64 | 0 | 1815 | 0.0 … 4002000.0 |
| created | str | 0 | 52202 | 2021-05-24 15:29:29+00:00 … 2023-04-28 19:53:25+00:00; không phân tích được: 0 |
| proposal_title | str | 0 | 1512 |  |
| proposal_type | str | 0 | 8 |  |
| threshold | float64 | 0 | 24 | 0.0 … 10800000.0 |
| status | str | 0 | 4 |  |

## data/processed/votes_joined_validated.csv

52902 bản ghi; 18 cột; 16869672 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Member | str | 0 | 4116 |  |
| Snapshot ID | str | 0 | 1687 |  |
| Created | str | 0 | 52864 | 2021-05-24 15:29:29+00:00 … 2023-04-30 09:47:31+00:00; không phân tích được: 0 |
| Proposal Title | str | 0 | 1531 |  |
| Choice # | int64 | 0 | 8 | 1 … 8 |
| Choice | str | 2 | 631 |  |
| Vote Weight | float64 | 0 | 50896 | 2.6302855949686065e-05 … 100.0 |
| Total VP | float64 | 0 | 15238 | 5.000000229590721 … 14087309.847222222 |
| MANA VP | float64 | 0 | 13595 | 0.0 … 8854693.0 |
| Names VP | int64 | 0 | 331 | 0 … 210500 |
| LAND VP | int64 | 0 | 197 | 0 … 7096000 |
| Delegated VP | float64 | 0 | 1850 | 0.0 … 4002000.0 |
| L1 Wearables VP | int64 | 0 | 157 | 0 … 63083 |
| Rental VP | int64 | 0 | 14 | 0 … 190000 |
| Proposal ID | str | 0 | 1687 |  |
| Type | str | 0 | 8 |  |
| Status | str | 0 | 5 |  |
| Threshold | float64 | 0 | 29 | 0.0 … 10800000.0 |

## data/processed/votes_unmatched.csv

631 bản ghi; 18 cột; 149347 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Member | str | 0 | 283 |  |
| Snapshot ID | str | 0 | 129 |  |
| Created | str | 0 | 631 | 2021-05-29 11:01:16+00:00 … 2023-04-24 20:23:32+00:00; không phân tích được: 0 |
| Proposal Title | str | 0 | 87 |  |
| Choice # | int64 | 0 | 4 | 1 … 4 |
| Choice | str | 0 | 24 |  |
| Vote Weight | float64 | 0 | 575 | 0.0001739596210415 … 100.0 |
| Total VP | float64 | 0 | 301 | 5.00554336 … 2026000.0 |
| MANA VP | float64 | 0 | 270 | 0.0 … 43200.42100001 |
| Names VP | int64 | 0 | 29 | 0 … 150700 |
| LAND VP | int64 | 0 | 27 | 0 … 2026000 |
| Delegated VP | float64 | 0 | 33 | 0.0 … 749034.5018657064 |
| L1 Wearables VP | int64 | 0 | 20 | 0 … 14547 |
| Rental VP | int64 | 0 | 1 | 0 … 0 |
| Proposal ID | float64 | 631 | 0 |  |
| Type | float64 | 631 | 0 |  |
| Status | float64 | 631 | 0 |  |
| Threshold | float64 | 631 | 0 |  |

## data/raw/MANA-USD.csv

1828 bản ghi; 7 cột; 117833 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Date | str | 0 | 1828 | 2018-05-07 00:00:00+00:00 … 2023-05-08 00:00:00+00:00; không phân tích được: 0 |
| Open | float64 | 2 | 1813 | 0.018424 … 5.199132 |
| High | float64 | 2 | 1820 | 0.022128 … 5.902317 |
| Low | float64 | 2 | 1820 | 0.014051 … 4.820426 |
| Close | float64 | 2 | 1817 | 0.018649 … 5.479181 |
| Adj Close | float64 | 2 | 1817 | 0.018649 … 5.479181 |
| Volume | float64 | 2 | 1826 | 920000.0 … 27574037170.0 |

## data/raw/proposals.csv

1689 bản ghi; 16 cột; 557150 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Proposal ID | str | 0 | 1689 |  |
| Snapshot ID | str | 0 | 1689 |  |
| Author | str | 0 | 872 |  |
| Type | str | 0 | 8 |  |
| Title | str | 0 | 1532 |  |
| Started | str | 0 | 1689 | 2021-05-24 15:29:00.967000+00:00 … 2023-04-30 06:16:00.848000+00:00; không phân tích được: 0 |
| Ended | str | 0 | 1689 | 2021-05-31 15:29:00.967000+00:00 … 2023-05-14 06:16:00.759000+00:00; không phân tích được: 0 |
| Threshold | int64 | 0 | 29 | 0 … 10800000 |
| Status | str | 0 | 5 |  |
| Forum Topic | int64 | 0 | 1689 | 803 … 19151 |
| Total VP | float64 | 0 | 1685 | 0.0 … 20950875.678828225 |
| MANA VP | float64 | 0 | 1683 | 0.0 … 13052496.910774712 |
| LAND VP | int64 | 0 | 494 | 0 … 7716000 |
| NAMES VP | int64 | 0 | 768 | 0 … 523900 |
| DELEGATED VP | float64 | 0 | 1060 | 0.0 … 14051459.909329273 |
| Votes | int64 | 0 | 257 | 0 … 385 |

## data/raw/votes.csv

53533 bản ghi; 14 cột; 13640511 byte; 0 dòng trùng toàn bộ.

| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |
|---|---|---:|---:|---|
| Member | str | 0 | 4133 |  |
| Snapshot ID | str | 0 | 1816 |  |
| Created | str | 0 | 53495 | 2021-05-24 15:29:29+00:00 … 2023-04-30 09:47:31+00:00; không phân tích được: 0 |
| Proposal Title | str | 0 | 1569 |  |
| Choice # | int64 | 0 | 8 | 1 … 8 |
| Choice | str | 2 | 636 |  |
| Vote Weight | float64 | 0 | 51470 | 2.63028559496e-05 … 100.0 |
| Total VP | float64 | 0 | 15274 | 5.000000229590721 … 14087309.847222222 |
| MANA VP | float64 | 0 | 13628 | 0.0 … 8854693.0 |
| Names VP | int64 | 0 | 331 | 0 … 210500 |
| LAND VP | int64 | 0 | 197 | 0 … 7096000 |
| Delegated VP | float64 | 0 | 1853 | 0.0 … 4002000.0 |
| L1 Wearables VP | int64 | 0 | 157 | 0 … 63083 |
| Rental VP | int64 | 0 | 14 | 0 … 190000 |

**Chú ý chính sách thiếu:** pandas mặc định đọc literal `N/A` thành null. Hai ô Choice bị đếm thiếu trong raw thực tế là nhãn `N/A` tại bản ghi 9784 và 9807, không phải ô trống. Nhãn phải được bảo toàn khi chuẩn hóa sau này. Kiểm tra đọc lại bằng `keep_default_na=False` được ghi trong báo cáo.

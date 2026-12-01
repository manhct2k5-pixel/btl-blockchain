"""Real recorded proposal and explicitly hypothetical QC1 replay/simulation."""
from functools import lru_cache
from pathlib import Path
import gzip
import json
import numpy as np
import pandas as pd

from .engine import ALPHAS, lesson_snapshot, load_history
from qc1_v3.mechanism import evaluate

FEATURED_ID = 'QmchxF8CU2ehk9svKfZUSUCpzqwEsFG6ZDEanQhmdiaEaL'


@lru_cache(maxsize=1)
def load_case_metadata():
    with gzip.open(Path(__file__).parent/'data/proposal_metadata.json.gz','rt',encoding='utf-8') as f:
        return json.load(f)


def analyze_case(card, alphas=ALPHAS):
    rows = []
    for alpha in alphas:
        full = lesson_snapshot(card, alpha)
        j = full['whale_index']
        removed = lesson_snapshot(card, alpha, j)
        b, q = full['before']['M0'], full['before']['QC1']
        rows.append(dict(alpha=alpha, m0_pass=b['passed'], qc1_pass=q['passed'],
            m0_without=removed['current']['M0']['passed'], qc1_without=removed['current']['QC1']['passed'],
            m0_pivotal=b['pivotal'], qc1_pivotal=q['pivotal'], raw_yes=b['raw_yes'],raw_no=b['raw_no'],
            effective_yes=q['effective_yes'],without_effective_yes=removed['current']['QC1']['effective_yes'],
            whale_id=card['wallet_ids'][j] if j is not None else None,
            whale_vp=card['weights'][j] if j is not None else 0,
            blocked=b['passed'] and not q['passed'], new_pivotal=not b['pivotal'] and q['pivotal']))
    return pd.DataFrame(rows)


@lru_cache(maxsize=1)
def get_featured_case():
    card = next(p for p in load_history() if p['id'] == FEATURED_ID)
    counts = {a:np.zeros(4,dtype=int) for a in ALPHAS}
    # Matched observed VP vector and threshold; hypothetical independent votes.
    # Keep all fifty seeds, regardless of their result. No calibrated behavior.
    for seed in range(2026,2076):
        rng = np.random.default_rng(seed)
        part = rng.random((10,len(card['weights']))) < .70
        u = rng.random(part.shape)
        votes = np.where(u < .68, 1, np.where(u < .73, 2, 0))
        for active, choices in zip(part,votes):
            w = [v for v,flag in zip(card['weights'],active) if flag]
            c = choices[active].tolist()
            b = evaluate(w,c,card['threshold'],'1')
            for a in ALPHAS:
                q = b if a == '1' else evaluate(w,c,card['threshold'],a)
                counts[a] += [b['passed'],q['passed'],b['withdrawal'],q['withdrawal']]
    rows = [dict(alpha=a,m0_pass_rate=v[0]/500,qc1_pass_rate=v[1]/500,
                 m0_pivotal_rate=v[2]/500,qc1_pivotal_rate=v[3]/500,n=500,seed_count=50,
                 assumption='VP và T quan sát; 50 seed ×10 phiếu giả định; tham gia 70%, Thuận 68%, trắng 5%; không hiệu chỉnh.')
            for a,v in counts.items()]
    return dict(card=card, metadata=load_case_metadata()[FEATURED_ID], analysis=analyze_case(card),
                matched=pd.DataFrame(rows),
                comparison_note='Lịch sử là 25 ví đều Thuận; mô phỏng cho phép vắng mặt, Chống và trắng nên kết quả khác là dự kiến theo giả định. Giữ cùng VP/T không làm hai mẫu tương đương về hành vi. Không dùng mô phỏng này để xác nhận H1–H3 hoặc dự báo DAO.')

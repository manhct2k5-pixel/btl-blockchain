"""Read-only data/provenance audit; verify protected source hashes after upgrade."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import math
import sys
import os

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
from dao_demo.engine import load_history, export_json
from dao_demo.cases import load_case_metadata


def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def audit():
    base=ROOT/'datasets/decentraland_2020_2026_research'
    proposals=json.loads((base/'proposals.json').read_text(encoding='utf-8'))
    votes=json.loads((base/'votes.json').read_text(encoding='utf-8'))
    byid={p['id']:p for p in proposals}
    latest={}; duplicates=0; invalid_vp=0; strategy_mismatch=0; after_end=0
    for v in votes:
        pid=v['proposal']['id']; key=(pid,v['voter'].lower())
        if key in latest:duplicates+=1
        if key not in latest or (v['created'],v['id'])>(latest[key]['created'],latest[key]['id']):latest[key]=v
        if not isinstance(v['vp'],(int,float)) or not math.isfinite(v['vp']) or v['vp']<0:invalid_vp+=1
        if not math.isclose(sum(v['vp_by_strategy']),v['vp'],rel_tol=1e-9,abs_tol=1e-6):strategy_mismatch+=1
        if pid in byid and v['created']>byid[pid]['end']:after_end+=1
    cards=load_history(); meta=load_case_metadata()
    card_errors=[]
    for p in cards:
        if len(p['wallet_ids'])!=len(set(p['wallet_ids'])):card_errors.append([p['id'],'duplicate_wallet'])
        if not len(p['weights'])==len(p['choices'])==len(p['wallet_ids']):card_errors.append([p['id'],'length'])
        if p['id'] not in meta:card_errors.append([p['id'],'missing_metadata'])
        labels=[s.lower().strip() for s in byid[p['id']]['choices']]
        for wallet,weight,choice in zip(p['wallet_ids'],p['weights'],p['choices']):
            raw=latest.get((p['id'],wallet.lower()))
            if raw is None or Fraction(str(raw['vp']))!=Fraction(str(weight)):
                card_errors.append([p['id'],wallet,'vp_mismatch'])
            elif choice != {'yes':1,'no':0,'abstain':2}.get(labels[raw['choice']-1]):
                card_errors.append([p['id'],wallet,'choice_mismatch'])
    feature_meta=json.loads((ROOT/'RESEARCH_HANDOVER_V2/data/feature_metadata.json').read_text(encoding='utf-8'))
    future=[p['id'] for p in feature_meta if not p['max_observed_end']<p['start']]
    preservation=json.loads((ROOT/'artifacts/demo_upgrade_20261202/baseline/protected_hashes.json').read_text(encoding='utf-8'))
    # Older baseline schema may wrap the manifest under files.
    protected=preservation.get('files',preservation)
    changed=[]
    for name,digest in protected.items():
        if isinstance(digest,dict):digest=digest['sha256']
        path=ROOT/name
        if not path.is_file() or sha(path)!=digest:changed.append(name)
    result=dict(raw_proposals=len(proposals),duplicate_proposal_ids=len(proposals)-len(byid),
        raw_votes=len(votes),duplicate_proposal_wallet_votes=duplicates,invalid_vp=invalid_vp,
        vp_component_sum_mismatches=strategy_mismatch,ballots_after_proposal_end=after_end,
        grade_B_cards=len(cards),card_types=dict(Counter(p['type'] for p in cards)),
        thresholds=dict(Counter(str(p['threshold']) for p in cards)),card_errors=card_errors,
        past_only_features=len(feature_meta),future_leak_violations=future,
        protected_files_verified=len(protected),protected_changed=changed,
        delegation_scope='Use final Snapshot vp exactly once per recorded wallet ballot. Never add wallet balances or vp_by_strategy again. Cannot identify owners, delegated principals or Sybil accounts from this audit.',
        historical_rule_scope='B only. POI registry mentions rounding of winning VP; QC1 M0 uses exact raw >=T by protocol, not full production certification.',
        overlapping_sources='Use one frozen dataset; never concatenate newer overlapping collections.')
    out=Path(os.environ.get('DAO_DEMO_AUDIT_OUTPUT',ROOT/'artifacts/demo_upgrade_20261202/review/data_audit.json'))
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(export_json(result),encoding='utf-8')
    print(export_json(result))
    if card_errors or future or changed or invalid_vp or len(proposals)!=len(byid):raise SystemExit(1)
    return result


if __name__=='__main__':audit()

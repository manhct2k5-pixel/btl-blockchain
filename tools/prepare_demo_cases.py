"""Join frozen Snapshot/governance metadata, never add or alter vote weights."""
from datetime import datetime, timezone
import csv
import gzip
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from dao_demo.engine import load_history


def build():
    base = ROOT/'datasets/decentraland_2020_2026_research'
    raw = json.loads((base/'proposals.json').read_text(encoding='utf-8'))
    gov = json.loads((base/'governance.json').read_text(encoding='utf-8'))
    snapshots = {p['id']:p for p in raw}
    governance = {p['snapshot_id']:p for p in gov if p.get('snapshot_id')}
    rules = {p['rule_id']:p for p in csv.DictReader((ROOT/'RESEARCH_HANDOVER_V3/GOVERNANCE_RULE_REGISTRY_V3.csv').open(encoding='utf-8-sig'))}
    metadata = {}
    for card in load_history():
        pid = card['id']
        p, g, rule = snapshots[pid], governance.get(pid, {}), rules[card['rule_id']]
        metadata[pid] = dict(id=pid, title=p['title'], body=p.get('body',''),
            start_iso=datetime.fromtimestamp(p['start'],timezone.utc).isoformat(),
            end_iso=datetime.fromtimestamp(p['end'],timezone.utc).isoformat(),
            snapshot_url=f'https://snapshot.org/#/snapshot.dcl.eth/proposal/{pid}',
            governance_url=f"https://governance.decentraland.org/proposal/?id={g['id']}" if g.get('id') else None,
            governance_id=g.get('id'), official_status=card.get('official_status'),
            official_vote_pass=card.get('official_vote_pass'), enacted=card.get('enacted'),
            rule_sources=rule['sources'].split(';'), rule_note=rule['timing_semantics'], evidence='B',
            body_sha256=hashlib.sha256(p.get('body','').encode()).hexdigest(),
            provenance='Joined by exact Snapshot id from frozen proposal_cards and raw proposals/governance; not a new live data collection.')
    out = ROOT/'dao_demo/data/proposal_metadata.json.gz'
    out.parent.mkdir(parents=True, exist_ok=True)
    with gzip.GzipFile(filename=str(out), mode='wb', mtime=0) as f:
        f.write(json.dumps(metadata,ensure_ascii=False).encode('utf-8'))
    print(f'{len(metadata)} proposal metadata records: {out}')


if __name__ == '__main__':
    build()

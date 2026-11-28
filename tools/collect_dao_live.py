"""Collect a separate, traceable Snapshot/Governance dataset; never alter research inputs."""
import argparse
import csv
import hashlib
import json
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import requests

API = 'https://hub.snapshot.org/graphql'
GOV = 'https://governance.decentraland.org/api/proposals'
SPACE = 'snapshot.dcl.eth'
PF = ('id ipfs author created updated title body choices start end snapshot state type network '
      'strategies{name network params} scores scores_total scores_state votes quorum quorumType space{id}')
VF = 'id ipfs voter created choice vp vp_by_strategy vp_state proposal{id} space{id}'


def validate_interval(start, cutoff, now=None):
    lo = datetime.fromisoformat(start)
    hi = datetime.fromisoformat(cutoff)
    now = now or datetime.now(timezone.utc)
    if lo.tzinfo is None or hi.tzinfo is None:
        raise ValueError('Collection interval requires explicit timezone')
    if lo > hi or hi > now:
        raise ValueError('Collection cutoff must be between start and current time')


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def write_csv(path, rows, columns=None):
    columns = columns or list(dict.fromkeys(k for row in rows for k in row))
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v
                             for k, v in row.items()})


def iso(seconds):
    return datetime.fromtimestamp(int(seconds), timezone.utc).isoformat()


class Collector:
    def __init__(self, root):
        self.root = root
        (root / 'raw').mkdir(parents=True, exist_ok=True)
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'DecentralandResearchDataset/1.0', 'Accept': 'application/json'})
        self.last_request = 0
        self.refs = {}

    def fetch(self, label, url, payload=None):
        key = hashlib.sha256(json.dumps([url, payload], sort_keys=True).encode()).hexdigest()[:16]
        for attempt in range(5):
            raw = self.root / 'raw' / f'{label}_{key}_{attempt}.json'
            if raw.exists():
                try:
                    obj = json.loads(raw.read_text(encoding='utf-8'))
                    if self.valid(obj, payload):
                        self.reference(obj, raw, payload)
                        return obj
                except ValueError:
                    pass
                continue
            time.sleep(max(0, 1.1 - (time.monotonic() - self.last_request)))
            now = datetime.now(timezone.utc).isoformat()
            status, error, body = '', '', b''
            try:
                self.last_request = time.monotonic()
                r = (self.session.post(url, json=payload, timeout=60) if payload is not None
                     else self.session.get(url, timeout=60))
                status, body = r.status_code, r.content
                obj = r.json()
                if not r.ok or not self.valid(obj, payload):
                    error = str(obj)[:500]
            except (requests.RequestException, ValueError) as exc:
                error = str(exc)
                obj = {'_error': error}
            raw.write_bytes(body or json.dumps(obj).encode())
            record = dict(label=label, url=url, method='POST' if payload is not None else 'GET',
                          request_json=json.dumps(payload, ensure_ascii=False), retrieved_at_utc=now,
                          http_status=status, error=error, raw_file=raw.relative_to(self.root).as_posix(),
                          sha256=hashlib.sha256(raw.read_bytes()).hexdigest())
            log = self.root / 'source_log.csv'
            with log.open('a', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, fieldnames=list(record))
                if f.tell() == 0:
                    w.writeheader()
                w.writerow(record)
            if not error:
                self.reference(obj, raw, payload)
                return obj
            print('RETRY', label, status, error[:150], flush=True)
            time.sleep(min(20, 2 ** attempt))
        raise RuntimeError(f'Collection incomplete: {label}; see source_log.csv. Rerun to resume.')

    @staticmethod
    def valid(obj, payload):
        return isinstance(obj, dict) and (('data' in obj and not obj.get('errors')) if payload is not None
                                        else obj.get('ok') is True)

    def reference(self, obj, raw, payload):
        if payload is None:
            items = obj.get('data', [])
        else:
            items = [r for batch in obj['data'].values() if isinstance(batch, list) for r in batch]
        ref = dict(source_raw_file=raw.relative_to(self.root).as_posix(),
                   source_sha256=hashlib.sha256(raw.read_bytes()).hexdigest())
        for row in items:
            self.refs[row['id']] = ref

    def gql(self, label, query):
        return self.fetch(label, API, {'query': query})['data']


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--start', default='2023-01-01T00:00:00+00:00')
    ap.add_argument('--cutoff', help='Fixed ISO cutoff for repeatability; defaults to collection start UTC')
    args = ap.parse_args()
    root = args.output.resolve()
    root.mkdir(parents=True, exist_ok=True)
    config_path = root / 'collection_config.json'
    if config_path.exists():
        cfg = json.loads(config_path.read_text(encoding='utf-8'))
        if cfg['start_utc'] != args.start or (args.cutoff and cfg['cutoff_utc'] != args.cutoff):
            raise ValueError('Use a different output folder to change the collection interval')
    else:
        cfg = dict(space=SPACE, start_utc=args.start,
                   cutoff_utc=args.cutoff or datetime.now(timezone.utc).isoformat(),
                   scope='Proposals created within interval; retained votes available at retrieval, created <= cutoff')
        validate_interval(cfg['start_utc'], cfg['cutoff_utc'])
        write_json(config_path, cfg)
    validate_interval(cfg['start_utc'], cfg['cutoff_utc'])
    lo, hi = [int(datetime.fromisoformat(cfg[k]).timestamp()) for k in ('start_utc', 'cutoff_utc')]
    write_json(root / 'STATUS.json', dict(status='COLLECTING', config=cfg))
    c = Collector(root)
    proposals = []
    skip = 0
    while True:
        query = ('{proposals(first:1000,skip:' + str(skip) + ',where:{space:"' + SPACE
                 + '",created_gte:' + str(lo) + ',created_lte:' + str(hi)
                 + '},orderBy:"created",orderDirection:asc){' + PF + '}}')
        batch = c.gql(f'proposals_{skip:06d}', query)['proposals']
        proposals.extend(batch)
        print('PROPOSALS', len(proposals), flush=True)
        if len(batch) < 1000:
            break
        skip += 1000
    if len({p['id'] for p in proposals}) != len(proposals):
        raise ValueError('Proposal pagination contains duplicate IDs')
    write_json(root / 'proposals.json', proposals)
    ids = sorted(p['id'] for p in proposals)
    groups = [ids[i:i + 32] for i in range(0, len(ids), 32)]
    todo, votes, pages = [(g, 0) for g in groups], [], []
    while todo:
        chunk, todo = todo[:5], todo[5:]
        parts = []
        for i, (group, offset) in enumerate(chunk):
            parts.append(f'p{i}:votes(first:1000,skip:{offset},where:{{proposal_in:'
                         + json.dumps(group) + f',created_lte:{hi}'
                         + '},orderBy:"id",orderDirection:asc){' + VF + '}')
        label = f'votes_{len(pages):06d}'
        data = c.gql(label, '{' + ' '.join(parts) + '}')
        for i, (group, offset) in enumerate(chunk):
            batch = data[f'p{i}']
            votes.extend(batch)
            pages.append(dict(label=label, snapshot_ids=group, offset=offset, rows=len(batch)))
            if len(batch) == 1000:
                todo.append((group, offset + 1000))
        print('VOTES', len(votes), 'pages', len(pages), 'pending', len(todo), flush=True)
    if len({v['id'] for v in votes}) != len(votes):
        raise ValueError('Vote pagination contains duplicate IDs; do not silently deduplicate')
    write_json(root / 'votes.json', votes)
    write_csv(root / 'vote_pagination.csv', pages)
    governance, offset = [], 0
    while True:
        data = c.fetch(f'governance_{offset:06d}', f'{GOV}?limit=100&offset={offset}')
        batch = data['data']
        governance.extend(batch)
        print('GOVERNANCE', len(governance), flush=True)
        if len(batch) < 100:
            break
        offset += 100
    if len({g['id'] for g in governance}) != len(governance):
        raise ValueError('Governance pagination contains duplicate IDs')
    governance = [g for g in governance if g.get('snapshot_id') in set(ids)]
    write_json(root / 'governance.json', governance)
    by_gov = {}
    for g in governance:
        by_gov.setdefault(g.get('snapshot_id'), []).append(g)
    counts = Counter(v['proposal']['id'] for v in votes)
    wallet_pairs = Counter((v['proposal']['id'], v['voter'].lower()) for v in votes)
    conflicts = {sid for (sid, _), n in wallet_pairs.items() if n > 1}
    prows = []
    for p in proposals:
        gs = by_gov.get(p['id'], [])
        prows.append(dict(snapshot_id=p['id'], title=p['title'], type=p['type'],
                          choices_json=p['choices'], created_utc=iso(p['created']),
                          start_utc=iso(p['start']), end_utc=iso(p['end']), snapshot=p['snapshot'],
                          network=p['network'], state=p['state'], source_vote_count=p['votes'],
                          collected_vote_count=counts[p['id']], vote_count_match=counts[p['id']] == p['votes'],
                          duplicate_wallet_proposal=p['id'] in conflicts,
                          scores_json=p['scores'], scores_total=p['scores_total'], scores_state=p['scores_state'],
                          strategies_json=p['strategies'], governance_matches=len(gs),
                          governance_observed_status=gs[0].get('status') if len(gs) == 1 else None,
                          source_url=API, proposal_url=f'https://snapshot.box/#/s:{SPACE}/proposal/{p["id"]}',
                          **c.refs[p['id']]))
    vrows = [dict(vote_id=v['id'], snapshot_id=v['proposal']['id'], voter=v['voter'],
                  voter_normalized=v['voter'].lower(), choice_json=v['choice'], vp=v['vp'],
                  vp_by_strategy_json=v['vp_by_strategy'], vp_state=v['vp_state'],
                  created_utc=iso(v['created']), source_url=API, **c.refs[v['id']]) for v in votes]
    write_csv(root / 'proposals.csv', prows)
    write_csv(root / 'votes.csv', vrows)
    previous = Path(__file__).resolve().parents[1] / 'research/data_enrichment'
    old_ids = set()
    for name in ('proposal_metadata.csv', 'recent/proposal_metadata.csv'):
        if (previous / name).exists():
            with (previous / name).open(encoding='utf-8-sig') as f:
                old_ids.update(r['snapshot_id'] for r in csv.DictReader(f))
    write_csv(root / 'new_proposals_vs_existing.csv', [r for r in prows if r['snapshot_id'] not in old_ids],
              list(prows[0]) if prows else ['snapshot_id'])
    manifest = dict(status='COLLECTED', config=cfg, finished_utc=datetime.now(timezone.utc).isoformat(),
                    proposals=len(proposals), votes=len(votes), wallets=len({v['voter'].lower() for v in votes}),
                    governance_records=len(governance), new_proposals_vs_existing=len(set(ids) - old_ids),
                    proposals_by_year=dict(Counter(iso(p['created'])[:4] for p in proposals)),
                    latest_proposal_utc=max((iso(p['created']) for p in proposals), default=None),
                    latest_vote_utc=max((iso(v['created']) for v in votes), default=None),
                    vote_count_mismatches=sum(counts[p['id']] != p['votes'] for p in proposals),
                    duplicate_wallet_proposals=len(conflicts), historical_replaced_votes_complete=False,
                    note='Live APIs are not an atomic archive. Retained votes, not all replaced/deleted versions. '
                         'Observed addresses are not verified people. Attack inputs are not observed.')
    write_json(root / 'MANIFEST.json', manifest)
    write_json(root / 'STATUS.json', dict(status='COLLECTED', manifest='MANIFEST.json'))
    print(json.dumps(manifest, ensure_ascii=True, indent=2), flush=True)


if __name__ == '__main__':
    main()

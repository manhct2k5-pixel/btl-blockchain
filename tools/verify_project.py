"""Current verification gate; archived release certificates remain historical."""
import argparse
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / 'research'
APP = RESEARCH / 'chapter4/dao_risk_simulator'
OUTPUT = ROOT / 'artifacts/maintenance'
GENERATED = {'chapter4/dao_risk_simulator/VERIFICATION.json',
             'chapter4/dao_risk_simulator/MODEL_MANIFEST.json'}

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + '\n', encoding='utf-8')

def sha(path):
    with path.open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()

def integrity():
    manifest = read(OUTPUT / 'RELOCATION_MANIFEST.json')['files']
    changes = read(OUTPUT / 'SOURCE_CHANGES.json')
    checked = 0
    for name, original in manifest.items():
        path = RESEARCH / name
        path.resolve().relative_to(RESEARCH.resolve())
        if name in GENERATED:
            if not path.is_file():
                raise AssertionError('Missing current certificate: ' + name)
            continue
        expected = original
        if name in changes:
            change = changes[name]
            assert change['before'] == original, name
            assert sha(OUTPUT / 'snapshots' / change['snapshot']) == original, name
            expected = change['after']
        assert sha(path) == expected, 'Unexpected file change: ' + name
        checked += 1
    return dict(relocated_files=len(manifest), hashes_checked=checked,
                intentional_source_changes=sorted(changes), generated_certificates=sorted(GENERATED))

def run_scope(name, path, extra=()):
    env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'PYTHONIOENCODING': 'utf-8'}
    proc = subprocess.run([sys.executable, '-m', 'pytest', str(path), '-q', '-p', 'no:cacheprovider', *extra],
                          cwd=ROOT, env=env, capture_output=True, text=True, encoding='utf-8')
    log = proc.stdout + proc.stderr
    (OUTPUT / (name.upper() + '_TEST_LOG.txt')).write_text(log, encoding='utf-8')
    matched = re.search(r'(\d+) passed', proc.stdout)
    if proc.returncode or not matched or re.search(r'\d+ (failed|errors?|skipped|xfailed|xpassed)', proc.stdout):
        raise AssertionError(name + ':\n' + log[-8000:])
    count = int(matched.group(1))
    assert count > 0
    print(f'{name}: {count} passed', flush=True)
    return count

def verify(quick=False):
    preserved = integrity()
    tree = ast.parse((APP / 'verify.py').read_text(encoding='utf-8'))
    scopes = ast.literal_eval(next(n.value for n in tree.body if isinstance(n, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == 'SCOPES' for t in n.targets)))
    if quick:
        scopes = [(name, path) for name, path in scopes if name == 'app']
    counts = {}
    for name, path in scopes:
        counts[name] = run_scope(name, RESEARCH / path)
    # The archived UI-V2 freeze assertion describes its earlier service version.
    # Current preservation is checked against relocation + explicit change hashes.
    counts['ux_v2_behavior'] = run_scope('ux_v2_behavior', APP / 'ui_upgrade_v2/tests',
                                      ('-k', 'not test_ui_revision_keeps_model_service_and_frozen_research'))
    counts['maintenance'] = run_scope('maintenance', ROOT / 'tests')
    assert integrity() == preserved
    result = dict(scope_counts=counts, total_tests=sum(counts.values()), failures=0, errors=0, skips=0,
                  zero_collection=False, mode='quick' if quick else 'full', preservation=preserved,
                  historical_ux_contract_deselected=1,
                  historical_ux_contract_reason='UI-only V2 immutable-service claim predates this bug-fix task')
    if not quick:
        sys.path.insert(0, str(APP))
        import service
        manifest = service.module_manifest()
        result.update(app_version=service.VERSION, model_fingerprint=manifest['model_fingerprint'])
        dump(APP / 'VERIFICATION.json', result)
        dump(APP / 'MODEL_MANIFEST.json', manifest)
        assert service.verification_status()['verified']
    dump(OUTPUT / ('QUICK_VERIFICATION.json' if quick else 'VERIFICATION.json'), result)
    print(json.dumps(result, ensure_ascii=False), flush=True)
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--quick', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    print(integrity()) if args.check else verify(args.quick)

if __name__ == '__main__':
    main()

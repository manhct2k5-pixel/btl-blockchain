"""Remove only generated Python caches within the resolved project directory."""
import argparse
import json
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE_NAMES = {'__pycache__', '.pytest_cache', '.ruff_cache', '.mypy_cache'}
EXCLUDED = {'.git', '.venv', 'venv', 'node_modules'}


def is_environment(path):
    """A project may use .venv-v3 or an arbitrarily named Python environment."""
    return path.name.startswith(('.venv-', 'venv-')) or (path / 'pyvenv.cfg').is_file()

def find_caches(root):
    root = root.resolve()
    found = []
    for current, directories, _ in os.walk(root, followlinks=False):
        for name in list(directories):
            path = Path(current) / name
            if path.is_symlink() or path.is_junction() or name in EXCLUDED or is_environment(path):
                directories.remove(name)
            elif name in CACHE_NAMES:
                path.resolve().relative_to(root)
                found.append(path)
                directories.remove(name)
    return sorted(found)

def clean(root, apply=False):
    root = root.resolve()
    paths = find_caches(root)
    for path in paths:
        resolved = path.resolve()
        resolved.relative_to(root)
        if resolved == root or path.name not in CACHE_NAMES or path.is_symlink() or path.is_junction():
            raise ValueError('Unsafe cache target')
        if apply:
            shutil.rmtree(path)
    return dict(applied=apply, count=len(paths), paths=[p.relative_to(root).as_posix() for p in paths])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    result = clean(ROOT, args.apply)
    target = ROOT / 'artifacts/maintenance/CACHE_CLEANUP.json'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(f"{result['count']} cache directories {'removed' if args.apply else 'found (dry run)'}")

if __name__ == '__main__':
    main()

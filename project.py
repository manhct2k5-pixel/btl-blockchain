"""Single entry point for local development and maintenance."""
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def main(argv=None):
    parser = argparse.ArgumentParser(description='DAO Risk Simulator — run, test, check, clean')
    commands = parser.add_subparsers(dest='command', required=True)
    run = commands.add_parser('run', help='Start the local Streamlit app')
    run.add_argument('--port', type=int, default=8501)
    test = commands.add_parser('test', help='Run tests in isolated processes')
    test.add_argument('--quick', action='store_true', help='App and maintenance checks only')
    commands.add_parser('check', help='Verify relocated research file hashes')
    commands.add_parser('qc2', add_help=False, help='Run QC2 experiments; qc2 --help for options')
    commands.add_parser('delegation', add_help=False, help='Run persistent QC2 research; delegation --help for options')
    qc2_ui = commands.add_parser('qc2-ui', help='Start the QC2 delegation workbench')
    qc2_ui.add_argument('--port', type=int, default=8502)
    clean = commands.add_parser('clean', help='List generated Python caches; --apply removes them')
    clean.add_argument('--apply', action='store_true')
    args, extra = parser.parse_known_args(argv)
    if extra and args.command not in ('qc2','delegation'):
        parser.error('unrecognized arguments: ' + ' '.join(extra))
    if args.command == 'delegation':
        command = [sys.executable, str(ROOT / 'tools/run_delegation_research.py'), *extra]
    elif args.command == 'qc2':
        command = [sys.executable, str(ROOT / 'tools/run_qc2_experiments.py'), *extra]
    elif args.command == 'qc2-ui':
        if not 1 <= args.port <= 65535:
            parser.error('--port must be between 1 and 65535')
        command = [sys.executable, '-m', 'streamlit', 'run', str(ROOT / 'qc2/app.py'),
                   '--server.address', '127.0.0.1', '--server.port', str(args.port),
                   '--server.headless', 'true', '--browser.gatherUsageStats', 'false']
    elif args.command == 'run':
        if not 1 <= args.port <= 65535:
            parser.error('--port must be between 1 and 65535')
        command = [sys.executable, '-m', 'streamlit', 'run',
                   str(ROOT / 'app.py'), '--server.address', '127.0.0.1',
                   '--server.port', str(args.port), '--server.headless', 'true',
                   '--browser.gatherUsageStats', 'false']
    elif args.command == 'clean':
        command = [sys.executable, str(ROOT / 'tools/clean_caches.py')]
        if args.apply:
            command.append('--apply')
    else:
        command = [sys.executable, str(ROOT / 'tools/verify_project.py')]
        if args.command == 'check':
            command.append('--check')
        elif args.quick:
            command.append('--quick')
    return subprocess.call(command, cwd=ROOT)

if __name__ == '__main__':
    raise SystemExit(main())

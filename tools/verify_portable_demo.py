"""Verify extracted portable app in a clean environment with remote sockets denied.

Invoke using the new environment's Python, not the repository virtualenv.
"""
import argparse
import hashlib
import importlib.metadata
import ipaddress
import json
from pathlib import Path
import socket
import subprocess
import sys
import time
import urllib.request
from zipfile import ZipFile


def run(package, output):
    package=Path(package).resolve()
    sys.path.insert(0,str(package))
    denied=[]
    original_connect=socket.socket.connect
    def local_only(sock,address):
        host=address[0] if isinstance(address,tuple) else address
        try:allowed=ipaddress.ip_address(host).is_loopback
        except ValueError:allowed=host=='localhost'
        if not allowed:
            denied.append(str(host));raise OSError('Offline verification blocks remote sockets')
        return original_connect(sock,address)
    socket.socket.connect=local_only
    from streamlit.testing.v1 import AppTest
    from dao_demo.batch import load_reference,run_batch,export_batch_zip
    from dao_demo.engine import replay_history
    import dao_demo.batch
    assert Path(dao_demo.batch.__file__).resolve().is_relative_to(package)
    manifest=json.loads((package/'MANIFEST_SHA256.json').read_text())
    for name,digest in manifest.items():assert hashlib.sha256((package/name).read_bytes()).hexdigest()==digest,name
    result=load_reference()
    assert result is not None and len(result['scenario_results'])==486
    assert len(result['seed_results'])==24300
    assert (package/'dao_demo/data/reference_rounds.csv.gz').is_file()
    assert replay_history('1/3')['summary']['qc1_pivotal']==28
    app=AppTest.from_file(str(package/'app.py'),default_timeout=120).run()
    assert not app.exception
    pages=['Khám phá cơ chế','Mô phỏng nhiều lượt','Kết quả T × α','Đối chiếu thực tế','Kết luận nghiên cứu']
    if 'Adaptive DAO Governance' in app.radio(key='demo_page').options:
        pages.append('Adaptive DAO Governance')
    if 'Adaptive Delegation Governance' in app.radio(key='demo_page').options:
        pages.append('Adaptive Delegation Governance')
    for page in pages:
        app.radio(key='demo_page').set_value(page).run()
        assert not app.exception,(page,[e.value for e in app.exception])
    if 'Adaptive Delegation Governance' in pages:
        app.button(key='dlg_initialize').click().run()
        app.button(key='dlg_round').click().run()
        assert not app.exception and app.session_state['dlg_sim'].round == 1
        assert json.loads(app.session_state['dlg_export'])['snapshot']['round'] == 1
        app.button(key='dlg_compare').click().run()
        assert not app.exception and len(app.session_state['dlg_comparison']['comparison']) == 5
        if (package/'artifacts/adaptive_delegation/summary.csv').exists():
            evidence=app.session_state['dlg_research_evidence']
            assert evidence['real_DAO_recommendation']=='insufficient_evidence'
            assert len(evidence['rows'])==5
            assert all(r['conditions']==32 for r in evidence['rows'])
    if 'Adaptive DAO Governance' in pages:
        app.radio(key='demo_page').set_value('Adaptive DAO Governance').run()
        app.selectbox(key='adaptive_type').set_value('draft').run()
        assert not app.exception
        app.button(key='adaptive_prepare').click().run()
        assert app.session_state['adaptive_zip'].startswith(b'PK')
    app.radio(key='demo_page').set_value('Đối chiếu thực tế').run()
    app.toggle(key='case_withdraw').set_value(True).run()
    assert app.session_state['case_snapshot']['current']['M0']['passed']
    assert not app.session_state['case_snapshot']['current']['QC1']['passed']
    batch=run_batch(dict(thresholds=[1000000],alphas=['1','1/3'],concentrations=['Cao'],
        participations=['Trung bình'],responses=[0],seeds=[2026,2027],n_proposals=5,ci_resamples=100))
    assert len(batch['rounds'])==20 and export_batch_zip(batch).startswith(b'PK')
    with socket.socket() as probe:
        probe.bind(('127.0.0.1',0));port=probe.getsockname()[1]
    proc=subprocess.Popen([sys.executable,'-m','streamlit','run',str(package/'app.py'),
        '--server.address','127.0.0.1','--server.port',str(port),'--server.headless','true',
        '--browser.gatherUsageStats','false'],cwd=package,
        stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    health=False
    try:
        for _ in range(40):
            if proc.poll() is not None:break
            try:
                with urllib.request.urlopen(f'http://127.0.0.1:{port}/_stcore/health',timeout=1) as r:
                    health=r.status==200
                    if health:break
            except (OSError,urllib.error.URLError):pass
            time.sleep(.25)
    finally:
        proc.terminate()
        try:proc.wait(timeout=10)
        except subprocess.TimeoutExpired:proc.kill();proc.wait()
    assert health,'CLI server health failed'
    report=dict(clean_environment_prefix=sys.prefix,python=sys.version.split()[0],
        packages={n:importlib.metadata.version(n) for n in ['streamlit','numpy','pandas','plotly']},
        package_path=str(package),manifest_files_verified=len(manifest),
        presentation_pages=pages,presentation_apptest='PASS',real_case_withdrawal='PASS',small_batch_and_export='PASS',
        bundled_reference='486 scenario cells / 24300 seed cells + full compressed raw',
        cli_server_health='PASS',remote_sockets_denied=denied,
        offline_scope='AppTest computational flow denies nonloopback socket connects. CLI child health checked locally; no firewall-level claim.',
        other_devices='Not tested on another physical machine or OS')
    Path(output).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=True))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('package');parser.add_argument('output')
    args=parser.parse_args();run(args.package,args.output)

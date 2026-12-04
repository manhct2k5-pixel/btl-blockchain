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
    import dao_demo.delegation_views
    assert Path(dao_demo.delegation_views.__file__).resolve().is_relative_to(package)
    manifest=json.loads((package/'MANIFEST_SHA256.json').read_text())
    for name,digest in manifest.items():
        assert hashlib.sha256((package/name).read_bytes()).hexdigest()==digest,name
    assert not any(name in manifest for name in (
        'dao_demo/views.py','dao_demo/adaptive_views.py','dao_demo/batch_views.py','qc2/app.py'))
    app=AppTest.from_file(str(package/'app.py'),default_timeout=120).run()
    assert not app.exception
    assert not any(item.key=='demo_page' for item in app.radio)
    assert [t.label for t in app.tabs]==['Mạng DAO','Đối chứng & kết quả','Đề xuất cho DAO']
    app.button(key='dlg_initialize').click().run()
    app.button(key='dlg_step').click().run()
    assert app.session_state['dlg_sim'].phase=='vote'
    app.button(key='dlg_round').click().run()
    assert not app.exception and app.session_state['dlg_sim'].round==1
    assert json.loads(app.session_state['dlg_export'])['snapshot']['round']==1
    app.number_input(key='dlg_compare_rounds').set_value(5)
    app.button(key='dlg_compare').click().run()
    assert not app.exception and len(app.session_state['dlg_comparison']['comparison'])==5
    evidence=app.session_state['dlg_research_evidence']
    assert evidence['real_DAO_recommendation']=='insufficient_evidence'
    assert len(evidence['rows'])==5 and all(r['conditions']==32 for r in evidence['rows'])
    app.button(key='dlg_start').click().run()
    app.button(key='dlg_pause').click().run()
    assert not app.exception and not app.session_state['dlg_running']
    pages=['Adaptive Delegation Governance']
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
        presentation_pages=pages,presentation_apptest='PASS',network_round_and_export='PASS',paired_comparison='PASS',
        bundled_reference='32 conditions x 5 mechanisms x 2 seed partitions; current summary only',
        cli_server_health='PASS',remote_sockets_denied=denied,
        offline_scope='AppTest computational flow denies nonloopback socket connects. CLI child health checked locally; no firewall-level claim.',
        other_devices='Not tested on another physical machine or OS')
    Path(output).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=True))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('package');parser.add_argument('output')
    args=parser.parse_args();run(args.package,args.output)

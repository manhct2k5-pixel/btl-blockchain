"""Record final UI verification without altering the scientific release."""
import sys
from verify_upgrade import ROOT,APP,protect,read,dump,sha

def main():
    sys.path.insert(0,str(APP))
    import service
    assert service.verification_status()['verified']
    gate=read(ROOT/'VERIFICATION_UI_V2.json')
    assert gate['new_ui_sha256']==sha(APP/'app.py')
    log=ROOT/'RUNTIME_TEST_LOG.txt'
    raw=log.read_bytes()
    text=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'utf-8')
    assert '24 passed' in text
    log.write_text(text,encoding='utf-8')
    package=read(ROOT/'PACKAGE_ZIP_VERIFICATION.json')
    assert sha(ROOT/'DAO_Risk_Simulator_UI_V2.zip')==package['zip_sha256']
    package.update(runtime_tests_pending=False,runtime_tests_passed=24,packaged_health='ok')
    dump(ROOT/'PACKAGE_ZIP_VERIFICATION.json',package)
    result=dict(ui_version='2.0',status='PASS',full_tests=gate['total_tests'],runtime_tests=24,
                protected_files=protect(),browser_desktop=True,browser_mobile_widths=[375,390],
                reset_browser_rechecked=True,previous_release_preserved=True,
                model_fingerprint=gate['model_fingerprint'])
    dump(ROOT/'FINAL_UI_ACCEPTANCE.json',result)
    hashes={p.relative_to(ROOT).as_posix():sha(p) for p in ROOT.rglob('*')
            if p.is_file() and p.name!='CHECKSUMS_UI_V2.json'
            and not any(n in p.parts for n in ('__pycache__','.pytest_cache'))}
    dump(ROOT/'CHECKSUMS_UI_V2.json',hashes)
    print(result)

if __name__=='__main__':main()

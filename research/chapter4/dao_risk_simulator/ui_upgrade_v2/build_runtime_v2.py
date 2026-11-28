"""Reuse the tested runtime packager; keep the V1 research release untouched."""
import sys,importlib.util,shutil
from pathlib import Path
from verify_upgrade import ROOT,APP,WS,protect,read,dump,sha

def main():
    sys.path.insert(0,str(APP));import service
    if not service.verification_status()['verified']:raise RuntimeError('Verify the current UI before packaging')
    original=WS/'chapter4/final_delivery'
    for name in ('requirements-lock.txt','test_runtime_release.py'):shutil.copy2(original/name,ROOT/name)
    spec=importlib.util.spec_from_file_location('runtime_packager_ui_v2',original/'build_release.py')
    sys.path.insert(0,str(original));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    module.ROOT=ROOT;module.WS=WS;module.protect=protect
    stage=module.build_stage();extracted=module.zip_stage(stage)
    old=ROOT/'DAO_Risk_Simulator_Runtime.zip';new=ROOT/'DAO_Risk_Simulator_UI_V2.zip'
    if new.exists():raise RuntimeError('Do not overwrite an already packaged UI release')
    old.rename(new)
    meta=read(ROOT/'PACKAGE_ZIP_VERIFICATION.json');meta.update(zip_path=str(new),zip_sha256=sha(new),ui_version='2.0')
    dump(ROOT/'PACKAGE_ZIP_VERIFICATION.json',meta)
    print('EXTRACTED_RUNTIME='+str(extracted))
    return extracted
if __name__=='__main__':main()

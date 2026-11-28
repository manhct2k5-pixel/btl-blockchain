"""Reexecute five frozen demos without overwriting their historical outputs."""
import sys
from delivery_common import ROOT,WS,read,dump,protect
sys.path.insert(0,str(WS/'chapter4/dao_risk_simulator'))
import demos,service

def main():
    replay=ROOT/'demo_verification';replay.mkdir(exist_ok=True);checks=[]
    original_app=WS/'chapter4/dao_risk_simulator'
    def verify_save(name,bundle):
        old=read(original_app/'demos'/name/'actual.json')
        assert bundle['results']==old['results'],name
        assert bundle['summary']==old['summary'],name
        exported=service.export_bundle(bundle);q=service.import_scenario(exported['scenario.json'].decode('utf-8'))
        assert q==bundle['request']
        checks.append(dict(variant=name,world_rows=len(bundle['results']),same_saved_results=True,roundtrip_config_equal=True))
    demos.ROOT=replay;demos.save=verify_save
    results=demos.run()
    result=dict(cases_passed=len(results),variants_verified=checks,exact_saved_results_match=True,
        no_original_output_overwritten=True,prior_files_unchanged=protect(),model_fingerprint=service.module_manifest()['model_fingerprint'])
    dump(ROOT/'DEMO_REEXECUTION.json',result);print(result)
if __name__=='__main__':main()

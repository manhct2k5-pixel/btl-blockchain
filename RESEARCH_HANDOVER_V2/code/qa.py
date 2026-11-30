"""Independent numerical and final artifact checks, separate from model fitting."""
import json
from pathlib import Path
from datetime import datetime,timezone
import shutil
import zipfile
import numpy as np
import pandas as pd
from PIL import Image,ImageOps
from openpyxl import load_workbook
from .common import ROOT,OUT,load,dump,sha
from .data import cards,timestamp


def ecdf_distance(a,b):
    a=np.sort(np.asarray(a,float));b=np.sort(np.asarray(b,float))
    a=a[np.isfinite(a)];b=b[np.isfinite(b)]
    if not len(a) or not len(b):return np.nan
    points=np.unique(np.r_[a,b])
    return float(np.max(np.abs(np.searchsorted(a,points,side='right')/len(a)-np.searchsorted(b,points,side='right')/len(b))))


def statistics():
    book={p['id']:p for p in cards()};checked=[]
    for path in sorted((OUT/'data/model_runs').glob('*/*/RESULT.json')):
        result=load(path)
        for c in result['tested_candidates']:
            frame=pd.read_csv(path.parent/f"predictions_config_{c['config_id']}.csv.gz")
            seed=int(frame.seed.min());g=frame[frame.seed==seed]
            observed=[book[i] for i in g.id]
            scores=pd.read_csv(path.parent/'test_runs.csv')
            row=scores[(scores.seed==seed)&(scores.config==c['config_id'])].iloc[0]
            for metric,col in [('MH1','total_vp'),('MH2','nakamoto'),('MH4','wallets')]:
                actual=ecdf_distance([p[col] if p[col] is not None else np.nan for p in observed],g[col])
                assert np.isclose(actual,row[metric],rtol=0,atol=1e-12),(path,metric,actual,row[metric])
                checked.append(dict(fold=result['fold']['name'],model=result['model'],metric=metric,seed=seed,
                     independent_ECDF_D=actual,saved_KS_D=float(row[metric])))
    dump(OUT/'logs/KS_STATISTIC_AUDIT.json',dict(all_equal=True,checks=len(checked),details=checked,
        note='SciPy may warn when exact p-value computation falls back to asymptotic. V2 uses D only, not that p-value; independent ECDF confirms D.'))
    print('Independent ECDF checks:',len(checked))


def preview():
    dest=ROOT/'artifacts/v2_figure_review';dest.mkdir(exist_ok=True)
    for start in (1,5,9):
        canvas=Image.new('RGB',(1800,1200),'white')
        for j in range(4):
            with Image.open(OUT/'figures'/f'{start+j:02d}.png') as im:
                thumb=ImageOps.contain(im,(900,600));canvas.paste(thumb,((j%2)*900,(j//2)*600))
        canvas.save(dest/f'{start:02d}.png')


def final():
    manifest=load(OUT/'MANIFEST_V2.json')
    for name,digest in manifest['files'].items():assert sha(OUT/name)==digest,name
    assert sha(ROOT/'research_results_v2.xlsx')==sha(OUT/'research_results_v2.xlsx')
    wb=load_workbook(OUT/'research_results_v2.xlsx',read_only=True)
    sheets=wb.sheetnames;wb.close()
    assert len(sheets)>=15
    for i in range(1,13):
        with Image.open(OUT/'figures'/f'{i:02d}.png') as im:assert min(im.size)>1000 and all(abs(v-300)<1 for v in im.info['dpi'])
        assert (OUT/'figures'/f'{i:02d}.svg').is_file() and (OUT/'figures'/f'{i:02d}_data.csv').is_file()
    required=['ROOT_CAUSE_ANALYSIS.md','GOVERNANCE_RULE_REGISTRY.csv','GOVERNANCE_RULE_EVIDENCE.md','VERIFIED_PROPOSALS.csv',
              'MODEL_COMPARISON.md','CALIBRATION_REPORT.md','TEMPORAL_VALIDATION_REPORT.md','HISTORICAL_REPLAY_V2.md',
              'SYBIL_THEORETICAL_ANALYSIS.md','HYPOTHESIS_TESTING_V2.md','ROBUST_OPTIMAL_ALPHA.md','EVIDENCE_LEVEL_ASSESSMENT.md',
              'CHATGPT_HANDOVER_V2.md','COMPLETION_STATUS_V2.json']
    assert all((OUT/name).is_file() for name in required)
    original=pd.read_csv(OUT/'configs/GOVERNANCE_RULE_REGISTRY_ORIGINAL.csv')
    current=pd.read_csv(OUT/'GOVERNANCE_RULE_REGISTRY.csv')
    assert original.equals(current[original.columns]),'Evidence classes/date bounds changed after replay'
    archive=ROOT/'RESEARCH_HANDOVER_V2.zip'
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in z.namelist())
        import hashlib
        for name,digest in manifest['files'].items():assert hashlib.sha256(z.read('RESEARCH_HANDOVER_V2/'+name)).hexdigest()==digest,name
        assert not any(Path(n).name=='.env' or '.git' in Path(n).parts for n in z.namelist())
    prior=load(OUT/'configs/V1_PRESERVATION.json')
    assert all(sha(ROOT/name)==h for name,h in prior['archives'].items())
    result=dict(all_passed=True,files_checked=len(manifest['files']),required_documents=len(required),workbook_sheets=sheets,
           publication_figures=12,related_tests=load(OUT/'tests/RESULTS_V2.json')['passed'],
           V1_archives_unchanged=True,model_execution=load(OUT/'logs/MODEL_EXECUTION.json'),
           zip_bytes=archive.stat().st_size,zip_sha256=sha(archive),workbook_sha256=sha(ROOT/'research_results_v2.xlsx'))
    dump(ROOT/'artifacts/V2_FINAL_VALIDATION.json',result)
    print(json.dumps(result,indent=2))


def repack():
    """Refresh packaging after visual QA notes, without regenerating scientific results."""
    for p in (ROOT/'qc1_v2').glob('*.py'):shutil.copy2(p,OUT/'code'/p.name)
    excluded=lambda p:p.name=='past_only_features.json.gz' or '__pycache__' in p.parts
    manifest=load(OUT/'MANIFEST_V2.json')
    manifest['files']={p.relative_to(OUT).as_posix():sha(p) for p in OUT.rglob('*') if p.is_file() and p.name!='MANIFEST_V2.json' and not excluded(p)}
    manifest['repacked_after_QA_utc']=datetime.now(timezone.utc).isoformat()
    dump(OUT/'MANIFEST_V2.json',manifest)
    temporary=ROOT/'RESEARCH_HANDOVER_V2.zip.tmp'
    with zipfile.ZipFile(temporary,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in OUT.rglob('*'):
            if p.is_file() and not excluded(p):z.write(p,p.relative_to(ROOT).as_posix())
    temporary.replace(ROOT/'RESEARCH_HANDOVER_V2.zip')
    print('Final V2 archive refreshed after visual QA')


if __name__=='__main__':
    import sys
    statistics() if 'statistics' in sys.argv else preview() if 'preview' in sys.argv else repack() if 'repack' in sys.argv else final()

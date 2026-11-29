"""Read-only final validation, with a receipt outside the immutable handover."""
from datetime import datetime,timezone
from pathlib import Path
import json
import zipfile
import numpy as np
import pandas as pd
from PIL import Image,ImageOps
from openpyxl import load_workbook
from .pipeline import ROOT,OUT,load,sha,dump


def preview_figures():
    target=ROOT/'artifacts/qc1_figure_review'
    target.mkdir(exist_ok=True)
    for start in (1,5,9,13):
        canvas=Image.new('RGB',(1800,1200),'white')
        for offset in range(4):
            with Image.open(OUT/'figures'/f'{start+offset:02d}.png') as im:
                thumb=ImageOps.contain(im,(900,600))
                canvas.paste(thumb,((offset%2)*900,(offset//2)*600))
        canvas.save(target/f'{start:02d}.png')


def main():
    checks={}
    expected_n=load(OUT/'configs/PILOT_DECISION.json')['selected_main_seeds']
    branches=['main','participation_low','participation_high','reaction_zero','reaction_high',
              'whale_cutoff_20','whale_cutoff_50','rounds_12','rounds_48']
    total=0
    for branch in branches:
        d=pd.read_csv(OUT/'data'/f'{branch}_runs.csv',dtype={'alpha':str})
        assert len(d)==expected_n*90,branch
        assert not d.duplicated(['alpha','concentration','wallets','seed']).any(),branch
        assert d.seed.nunique()==expected_n,branch
        assert (d.final_budget>=0).all(),branch
        total+=len(d)
    assert total==expected_n*90*9
    checks['formal_and_sensitivity_cells']=total
    h=pd.read_csv(OUT/'tables/Hypothesis_Testing.csv')
    assert len(h)==270 and set(h.status)<=set(['meets','fails','inconclusive'])
    checks['hypothesis_rows']=len(h)
    replay=pd.read_csv(OUT/'tables/Historical_Replay.csv',dtype={'alpha':str})
    assert (replay[replay.alpha=='1'].baseline_pass==replay[replay.alpha=='1'].qc1_pass).all()
    assert not ((~replay.baseline_pass)&replay.qc1_pass).any()
    checks['exploratory_replay_rows']=len(replay)
    for i in range(1,17):
        p=OUT/'figures'/f'{i:02d}.png'
        with Image.open(p) as im:
            assert min(im.size)>1000
            assert all(abs(x-300)<1 for x in im.info['dpi'])
        assert (OUT/'figures'/f'{i:02d}.svg').exists()
        assert (OUT/'figures'/f'{i:02d}_data.csv').exists()
    checks['figures_png_svg_csv']=16
    wb=load_workbook(OUT/'research_results.xlsx',read_only=True)
    assert len(wb.sheetnames)==15
    checks['workbook_sheets']=wb.sheetnames;wb.close()
    preservation=__import__('tools.verify_project',fromlist=['integrity']).integrity()
    checks['archived_input_preservation']=preservation
    repro=load(OUT/'logs/REPRODUCIBILITY.json')
    assert repro['all_equal'] and repro['recomputed_main_runs']==expected_n*90
    checks['recomputed_cells']=repro['recomputed_total_cells']
    manifest=load(OUT/'MANIFEST.json')
    for name,digest in manifest['files'].items():assert sha(OUT/name)==digest,name
    checks['handover_file_hashes_verified']=len(manifest['files'])
    archives={}
    for name in ('RESEARCH_HANDOVER.zip','RESEARCH_RAW_DATA.zip'):
        path=ROOT/name
        with zipfile.ZipFile(path) as z:
            assert z.testzip() is None
            assert all(not Path(m).is_absolute() and '..' not in Path(m).parts for m in z.namelist())
            assert not any(Path(m).name.startswith('.env') for m in z.namelist())
            if name=='RESEARCH_HANDOVER.zip':
                for member,digest in manifest['files'].items():
                    import hashlib
                    assert hashlib.sha256(z.read('RESEARCH_HANDOVER/'+member)).hexdigest()==digest,member
        archives[name]=dict(bytes=path.stat().st_size,sha256=sha(path))
    assert archives['RESEARCH_RAW_DATA.zip']['sha256']==manifest['raw_archive_sha256']
    receipt=dict(all_passed=True,verified_utc=datetime.now(timezone.utc).isoformat(),checks=checks,archives=archives)
    dump(ROOT/'artifacts/qc1_final_validation.json',receipt)
    print(json.dumps(receipt,ensure_ascii=True,indent=2))


if __name__=='__main__':
    import sys
    preview_figures() if '--figures' in sys.argv else main()

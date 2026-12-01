"""Independently reconcile all exported round counts against seed/cell tables."""
from pathlib import Path
import json
import sys
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from dao_demo.batch import load_reference,COUNTS,GROUP


def run():
    result=load_reference()
    raw=pd.read_csv(ROOT/'dao_demo/data/reference_rounds.csv.gz',dtype={'alpha':str})
    keys=GROUP+['seed']
    actual=raw.groupby(keys,sort=True)[COUNTS].sum().sort_index()
    expected=result['seed_results'].set_index(keys)[COUNTS].sort_index()
    pd.testing.assert_frame_equal(actual,expected,check_dtype=False)
    assert len(raw)==729000
    assert raw.groupby(['seed','proposal']).paired_draw_hash.nunique().max()==1
    m0keys=['threshold','concentration','participation','seed','proposal']
    assert raw.groupby(m0keys).m0_pass.nunique().max()==1
    assert raw.groupby(m0keys).m0_pivotal.nunique().max()==1
    a1=raw[raw.alpha=='1']
    assert (a1.m0_pass==a1.qc1_pass).all() and (a1.m0_pivotal==a1.qc1_pivotal).all()
    mechanical=raw[raw.response==0]
    assert not mechanical.identity_changed.any()
    assert (mechanical.m0_yes==mechanical.qc1_yes).all()
    assert (mechanical.m0_no==mechanical.qc1_no).all()
    wide=mechanical.pivot(index=m0keys,columns='alpha',values='qc1_pass')[['1','1/2','1/3','1/4','1/5','1/10']]
    assert not (np.diff(wide.to_numpy(int),axis=1)>0).any()
    assert not (raw.new_pivotal & raw.m0_pivotal).any()
    assert not (raw.lost_pivotal_blocked & ~raw.blocked).any()
    report=dict(raw_rows=len(raw),seed_rows=len(actual),scenario_cells=len(result['scenario_results']),
        all_count_columns_reconciled=True,common_random_draws=True,baseline_independent_of_alpha_response=True,
        alpha_one_equivalence=True,mechanical_same_ballots_and_whale=True,mechanical_pass_monotonic=True,
        feasible_alphas_by_T=result['recommendations'][['threshold','feasible_alphas','n_feasible']].to_dict('records'))
    path=ROOT/'artifacts/demo_upgrade_20261202/review/grid_verification.json'
    path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=True))


if __name__=='__main__':run()

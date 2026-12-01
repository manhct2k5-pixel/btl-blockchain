"""Independent exact oracle, pairing, gates and reproducible package checks."""
from copy import deepcopy
from fractions import Fraction
from io import BytesIO
from zipfile import ZipFile
import json
import numpy as np
import pandas as pd
import pytest

from dao_demo.batch import (DEFAULT_CONFIG, normalize_config, exact_vector_measure,
                            run_batch, summarize, export_batch_zip)
from dao_demo.cases import get_featured_case, load_case_metadata
from dao_demo.engine import load_history, replay_history, run_live_abm
from qc1_v3.mechanism import decide, evaluate, whale_index


def tiny(**kwargs):
    c=dict(thresholds=[0,1000000],alphas=['1','1/3','1/10'],
        concentrations=['Cao'],participations=['Trung bình'],responses=[0],
        n_wallets=12,n_proposals=8,seeds=[2026,2027,2028],ci_resamples=100)
    c.update(kwargs)
    return c


@pytest.mark.parametrize('w,c,t,a',[
    ([100,60,60],[[1,1,1]],100,'1/3'),
    ([50,50],[[1,1]],100,'1/2'),
    ([1,1],[[1,0]],0,'1/3'),
    ([0,0],[[1,1]],0,'1'),
    ([],[[]],0,'1/3'),
    ([100,60,60],[[2,1,1]],100,'1/3'),
    ([100,60,60],[[0,1,1]],100,'1'),
    ([100], [[-1]],0,'1'),
    ([1]*11,[[1]*11],5,'1/3'),
])
def test_vector_matches_exact_oracle_at_edges(w,c,t,a):
    votes=np.array(c,dtype=int)
    actual=exact_vector_measure(np.array(w,dtype=np.int64),votes,t,a)
    active=[i for i,v in enumerate(c[0]) if v>=0]
    oracle=evaluate([w[i] for i in active],[c[0][i] for i in active],t,a)
    assert actual['passed'][0] == oracle['passed']
    assert actual['pivotal'][0] == oracle['withdrawal']


def test_randomized_exact_oracle_and_fixed_identity():
    rng=np.random.default_rng(9851)
    for _ in range(15):
        w=rng.integers(0,200,size=18)
        votes=rng.integers(-1,3,size=(7,18))
        for t in [0,199,1000]:
            previous=np.ones(7,dtype=bool)
            for a in ['1','2/3','1/3','1/10']:
                result=exact_vector_measure(w,votes,t,a)
                assert not np.any(result['passed'] & ~previous)
                previous=result['passed']
                for i,ballot in enumerate(votes):
                    active=ballot>=0
                    oracle=evaluate(w[active].tolist(),ballot[active].tolist(),t,a)
                    assert result['passed'][i]==oracle['passed']
                    assert result['pivotal'][i]==oracle['withdrawal']
                    j=whale_index(w[active].tolist())
                    assert result['whale'][i] == (np.where(active)[0][j] if j is not None else -1)


@pytest.mark.parametrize('bad',[
    {'thresholds':[-1]}, {'thresholds':[True]}, {'thresholds':[.5]},
    {'alphas':['0']},{'alphas':['2']},{'alphas':['1/0']},{'alphas':['nan']},
    {'responses':[float('inf')]},{'responses':[True]}, {'seeds':[-1]},
    {'seeds':[]},{'concentrations':[]},{'participations':['invalid']},
    {'n_wallets':0},{'n_wallets':2.5},{'yes_prob':float('nan')},
    {'yes_prob':.9,'abstain_prob':.2}, {'unknown':1},
    {'n_wallets':500,'n_proposals':2000,'seeds':list(range(1000))},
])
def test_invalid_config_rejected_before_run(bad):
    with pytest.raises(ValueError): normalize_config(bad)


def test_config_canonicalizes_without_mutating_defaults():
    saved=deepcopy(DEFAULT_CONFIG)
    c=normalize_config(dict(thresholds='0, 1000000,1000000',alphas='0.5,1/2,1/3',seeds='1,2'))
    assert c['thresholds']==[0,1000000] and c['alphas']==['1/2','1/3']
    assert DEFAULT_CONFIG==saved


def test_batch_pairing_seed_replication_counts_and_exports():
    progress=[]
    result=run_batch(tiny(responses=[-.5,0,.5]),lambda *v:progress.append(v))
    other=run_batch(tiny(responses=[-.5,0,.5]))
    pd.testing.assert_frame_equal(result['rounds'],other['rounds'])
    pd.testing.assert_frame_equal(result['scenario_results'],other['scenario_results'])
    raw=result['rounds']
    assert len(raw)==2*3*3*3*8
    assert progress[-1][0]==progress[-1][1]
    assert raw.groupby(['seed','proposal']).paired_draw_hash.nunique().max()==1
    mechanical=raw[raw.response==0]
    assert not mechanical.identity_changed.any()
    identity=raw[raw.alpha=='1']
    assert (identity.m0_pass==identity.qc1_pass).all()
    assert (identity.m0_pivotal==identity.qc1_pivotal).all()
    assert not identity.identity_changed.any()
    for key,g in raw.groupby(['threshold','alpha','concentration','participation','response','seed']):
        row=result['seed_results']
        for name,value in zip(['threshold','alpha','concentration','participation','response','seed'],key):row=row[row[name]==value]
        assert len(row)==1
        assert row.iloc[0].m0_pass==g.m0_pass.sum()
        assert row.iloc[0].qc1_pivotal==g.qc1_pivotal.sum()
        assert row.iloc[0].n==len(g)
    with ZipFile(BytesIO(export_batch_zip(result))) as z:
        assert z.testzip() is None
        assert json.loads(z.read('config.json'))==result['config']
        assert 'rounds.csv' in z.namelist()


def test_adding_alpha_and_threshold_keeps_existing_results_identical():
    original=run_batch(tiny(thresholds=[1000000],alphas=['1/3']))
    larger=run_batch(tiny(thresholds=[0,1000000],alphas=['1','1/3']))
    subset=larger['rounds'].query('threshold==1000000 and alpha=="1/3"').reset_index(drop=True)
    pd.testing.assert_frame_equal(original['rounds'],subset)


def test_undefined_baseline_gray_not_invented_reduction():
    r=run_batch(tiny(thresholds=[1000000000]))
    assert r['scenario_results'].R.isna().all()
    assert set(r['cells'].status)=={'gray'}
    assert not r['cells'].feasible.any()
    assert 'Chưa đủ điều kiện' in r['recommendations'].iloc[0].conclusion


def test_gates_exact_boundaries_and_all_scenarios_not_average():
    rows=[]
    for conc,bp,qp,bv,qv in [('Thấp',90,85,25,20),('Cao',90,84,25,20)]:
        rows.append(dict(threshold=100,alpha='1/3',concentration=conc,participation='Cao',response=0,seed=1,
            n=100,m0_pass=bp,qc1_pass=qp,m0_pivotal=bv,qc1_pivotal=qv,blocked=bp-qp,
            new_pivotal=0,lost_pivotal_blocked=5,lost_pivotal_other=0,identity_changed=0,
            mean_participating_vp=200,t_available_ratio=.5,joint=(qp==85)))
    sf,cf,rf=summarize(pd.DataFrame(rows),normalize_config(tiny()))
    assert sf.iloc[0].h1 and sf.iloc[0].h2_proxy
    assert sf.iloc[1].h1 and not sf.iloc[1].h2_proxy
    assert cf.iloc[0].status=='amber' and not cf.iloc[0].feasible
    assert rf.iloc[0].n_feasible==0
    assert 'Không tìm được' in rf.iloc[0].conclusion


def test_real_case_metadata_join_and_historical_regression():
    assert len(load_case_metadata())==len(load_history())==133
    case=get_featured_case()
    assert 'Formal Process' in case['metadata']['title']
    assert case['metadata']['governance_id']=='5fd09520-ae73-11ec-87a7-6d2a41508231'
    assert case['analysis'].whale_id.nunique()==1
    a=case['analysis'].query('alpha=="1/3"').iloc[0]
    assert a.m0_pass and a.qc1_pass and a.m0_without and not a.qc1_without
    assert a.new_pivotal and not a.blocked
    assert a.without_effective_yes==pytest.approx(909416.3995804793,abs=.1)
    frozen=replay_history('1/3')['summary']
    assert frozen==dict(n=133,m0_pass=110,qc1_pass=97,m0_pivotal=25,qc1_pivotal=28,blocked=13,new_pivotal=16)


@pytest.mark.parametrize('change',[{'n_wallets':2.5},{'n_proposals':0},{'threshold':-1},{'yes_prob':2},{'seed':-1}])
def test_legacy_abm_rejects_invalid_input(change):
    config=dict(n_wallets=35,n_proposals=10,conc_level='Cao',part_level='Trung bình',yes_prob=.68,
                threshold=400000,alpha='1/3',response=0,seed=2026)
    config.update(change)
    with pytest.raises(ValueError):run_live_abm(**config)

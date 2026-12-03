from fractions import Fraction as F
import numpy as np
import pytest
from dao_demo.adaptive import search,policy_replay,metrics,roots,masks
from dao_demo.engine import load_history
from qc1_v3.mechanism import decide,evaluate,whale_index

def card(w,c,t=100):return dict(weights=w,choices=c,threshold=t,type='poi',id='test',wallet_ids=list(map(str,range(len(w)))))

def test_threshold_dependency_cannot_be_removed_at_fixed_T():
    p=card([100,40,30],[1,1,1]);r=search([p])
    same=r[(r.beta=='1')&(r.scope=='poi')]
    assert (same.genuine_relief==0).all()
    assert not ((same.passed==1)&(same.pivotal==0)).any()
    lower=policy_replay([p],'1/2','1').iloc[0]
    assert lower.m0_pivotal and lower.passed and not lower.pivotal and lower.genuine_relief

@pytest.mark.parametrize('a',['1','4/5','1/3','1/10'])
@pytest.mark.parametrize('beta',['1','9/10','1/2'])
def test_exact_roots_match_independent_decisions(a,beta):
    for p in load_history()[::13]:
        f,r=roots(p,beta);j=whale_index(p['weights']);t=F(str(p['threshold']))*F(beta)
        expected=decide(p['weights'],p['choices'],t,a)
        assert (f is not None and f<=F(a))==expected['passed']
        ww=[v for i,v in enumerate(p['weights']) if i!=j];cc=[v for i,v in enumerate(p['choices']) if i!=j]
        assert (r is not None and r<=F(a))==decide(ww,cc,t,a)['passed']

def test_net_loss_cannot_hide_blocked_and_new_counts():
    bp=np.array([True,False]);qp=~bp;bv=np.array([True,False]);qv=np.array([False,False])
    m=metrics(bp,bv,qp,qv,np.array([1,1]))
    assert m['L']==0 and m['blocked']==m['new_pass']==1
    assert m['genuine_relief']==0 and m['lost_blocked']==1
    assert not m['strict_no_new'] and m['changed_rate']==1

def test_missing_types_do_not_generate_empty_cohorts():
    assert all(m.any() for m in masks([card([100,60,60],[1,1,1])]).values())
    with pytest.raises(ValueError):metrics(np.array([]),np.array([]),np.array([]),np.array([]),np.array([]))

def test_historical_poi_threshold_relief_is_not_blocking():
    cards=[p for p in load_history() if p['type']=='poi'];r=policy_replay(cards,'9/10','1')
    assert r.m0_pivotal.sum()==4 and r.pivotal.sum()==2 and r.genuine_relief.sum()==2
    assert (r.m0_pass==r.passed).all()

def test_same_threshold_genuine_relief_always_zero_in_exact_search():
    r=search(load_history()[:8],betas=['1'])
    assert r.genuine_relief.sum()==0

def test_empirical_simulator_matches_fraction_oracle_fixed_whale():
    from tools.run_adaptive_simulation import measure
    rng=np.random.default_rng(9876)
    w=np.array([[100.,60.,60.],[30.1,20.2,10.3],[0.,0.,0.]])
    for _ in range(10):
        choices=rng.integers(-1,3,size=w.shape);target=np.array([0,1,-1])
        for t,a in [(100,'1/3'),(0,'1'),(20,'4/5')]:
            passed,piv=measure(w,choices,t,a,target)
            for i in range(3):
                active=choices[i]>=0;keep=active.copy()
                if target[i]>=0:keep[target[i]]=False
                d=decide(w[i,active].tolist(),choices[i,active].tolist(),t,a)
                rem=decide(w[i,keep].tolist(),choices[i,keep].tolist(),t,a)
                assert passed[i]==d['passed'] and piv[i]==(d['passed']!=rem['passed'])

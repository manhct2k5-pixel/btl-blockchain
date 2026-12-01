from fractions import Fraction as F
import numpy as np
import pytest
from qc1_v3.mechanism import decide,critical,evaluate,concentration,deduplicate
from qc1_v3.behavior import predict,fast_measure

@pytest.mark.parametrize('w,c,t,expected',[
    ([100],[1],100,True),([99],[1],100,False),([100,100],[1,0],100,False),
    ([],[],0,False),([1],[1],0,True),([1],[0],0,False),([60,40],[1,1],100,True),
    ([60,40],[0,0],0,False),([80,20],[2,1],20,True)])
def test_majority_and_threshold(w,c,t,expected):assert decide(w,c,t)['passed']==expected

def test_thirds_exact():
    assert decide([100,100,100],[1,1,1],100,'1/3')['passed']
    assert not decide([100,100],[1,1],100,'1/3')['passed']
    assert fast_measure([100,100,100],[1,1,1],100,'1/3')['passed']

def test_raw_majority_is_not_capped():
    # With full-weight capping Yes would lose 50 to 80. QC1 preserves raw 100>80.
    d=decide([100,40,40],[1,0,0],50,'1')
    assert d['passed']

def test_new_pivotal_counterexample():
    w=[100,60,60];c=[1,1,1]
    assert not evaluate(w,c,100,'1')['withdrawal']
    assert evaluate(w,c,100,'1/3')['withdrawal']

def test_no_whale_can_block_by_majority():
    w=[120,60,50];c=[0,1,1]
    assert evaluate(w,c,100)['withdrawal']
    assert critical(w,c,100) is None
    assert critical(w[1:],c[1:],100)==F(1,2)

def test_low_alpha_hides_pivotality_by_blocking():
    assert evaluate([100,20],[1,1],100)['withdrawal']
    d=evaluate([100,20],[1,1],100,'1/10')
    assert not d['passed'] and not d['withdrawal']

@pytest.mark.parametrize('w,c,t,root',[
    ([100,100,100],[1,1,1],100,F(1,3)),([10,90],[1,1],100,F(9,10)),
    ([50,50],[1,0],10,None),([1],[1],0,F(0)),([],[],0,None)])
def test_exact_roots(w,c,t,root):
    assert critical(w,c,t)==root
    if root and root>0:
        assert decide(w,c,t,root)['passed']
        assert not decide(w,c,t,root-F(1,100000))['passed']

def test_monotone_and_alpha1_equivalence():
    gen=np.random.default_rng(81)
    for _ in range(100):
        w=gen.integers(0,100,size=12).tolist();c=gen.integers(0,3,size=12).tolist();t=100
        passed=[decide(w,c,t,F(i,100))['passed'] for i in range(1,101)]
        assert passed==sorted(passed)
        assert passed[-1]==(sum(v for v,z in zip(w,c) if z==1)>sum(v for v,z in zip(w,c) if z==0) and sum(v for v,z in zip(w,c) if z==1)>=t)

def test_concentration():
    m=concentration([50,50]);assert m['hhi']==.5 and m['gini']==0 and m['nakamoto']==2
    m=concentration([100,0]);assert m['gini']==.5 and m['top1']==1 and m['nakamoto']==1
    assert concentration([])['hhi'] is None

def test_dedup_and_components_not_added():
    votes=[dict(proposal='p',wallet='ABC',id='1',created=1,vp=100,vp_by_strategy=[60,40]),
        dict(proposal='p',wallet='abc',id='2',created=2,vp=80,vp_by_strategy=[60,20]),
        dict(proposal='p',wallet='def',id='3',created=99,vp=1000)]
    out=deduplicate(votes,2);assert len(out)==1 and out[0]['vp']==80

def feature():return dict(id='p',start=10,max_observed_end=9,last_vp=[100.,50.],group=[0,0],group_rates=[.5],typecounts=[1,2],typetrials=[3,4],yescounts=[1,1],abstaincounts=[0,1],last_age=[1,2],threshold=50)

def test_seed_and_no_vp_creation():
    f=feature();a=predict(f,1,12);assert a==predict(f,1,12)
    assert a['total_vp']<=150 and a['wallets']<=2

def test_future_rejected():
    f=feature();f['max_observed_end']=10
    with pytest.raises(AssertionError):predict(f,1,12)

def test_v3_viewer_filters_and_has_no_legacy_controls():
    from streamlit.testing.v1 import AppTest
    from pathlib import Path
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app_v3.py'),default_timeout=60).run()
    assert not app.exception
    app.selectbox(key='v3_alpha').select('1/3').run()
    assert not app.exception
    assert any('Chưa đủ bằng chứng' in item.value for item in app.warning)
    keys={item.key for item in app.selectbox}
    assert {'v3_alpha','v3_type','v3_concentration','v3_participation','v3_response'}<=keys
    assert not any('wallets' in str(item.key) or 'split' in str(item.key) for item in app.selectbox)

@pytest.mark.parametrize('w,c,t,a', [([-1],[1],1,'1'),([True],[1],1,'1'),([float('nan')],[1],1,'1'),([1],[3],1,'1'),([1],[1],-1,'1'),([1],[1],1,'0'),([1],[1],1,'2')])
def test_invalid(w,c,t,a):
    with pytest.raises((ValueError,TypeError)):decide(w,c,t,a)

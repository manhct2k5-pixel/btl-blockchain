from dataclasses import replace
from fractions import Fraction as F
import numpy as np
import pytest
from qc1_research.core import decide,Config,simulate
from qc1_v2.data import critical_alpha,measure
from qc1_v2.models import forecast,legacy_forecast,diagnostic,score


def test_withdrawal_not_switch_and_common_denominator():
    d=measure([40,35,25],[1,1,0],30)
    assert d['passed'] and not d['withdrawal'] and d['switch']
    d=measure([1]*20,[1]*20,20)
    assert d['passed'] and not d['withdrawal']  # No wallet reaches 10%.
    assert not measure([],[],1)['withdrawal']


@pytest.mark.parametrize('yes,no,t,expected',[
    ([100,100,100],[],300,F(1,3)),([30,70],[],100,F(7,10)),
    ([100],[],100,F(1)),([10],[20],0,None),([10],[],0,F(0)),([10],[],20,None)])
def test_critical_alpha_exact(yes,no,t,expected):
    assert critical_alpha(yes,no,t)==expected
    if expected and t>0:
        assert decide(yes,no,t,expected)['passed']
        assert not decide(yes,no,t,expected-F(1,10**9))['passed']


def test_critical_alpha_random_oracle():
    rng=np.random.default_rng(5)
    for _ in range(200):
        yes=rng.integers(0,200,10).tolist();no=rng.integers(0,100,3).tolist();t=int(rng.integers(1,2000))
        a=critical_alpha(yes,no,t)
        assert (a is not None)==decide(yes,no,t)['passed']
        if a is not None:
            assert decide(yes,no,t,a)['passed']
            assert not decide(yes,no,t,a/2)['passed']


def toy():
    book={'past':dict(id='past',end=5,weights=[40,30,20],choices=[1,0,2],yes_wallet_share=1/3)}
    f=dict(id='target',start=10,end=20,type='poi',threshold=30,max_observed_end=5,
           pools={'365':['past']},risk_ids=['a','b','c'],last_vp=[40,30,20],counts=[1,1,1],trials=[1,1,1],
           typecounts=[1,1,1],typetrials=[1,1,1],yescounts=[1,0,0],abstaincounts=[0,0,1],
           last_age=[1,2,3],group=[0,1,2],group_rates=[.5]*6)
    return book,f


@pytest.mark.parametrize('model', ['M0-A','M0-B','M0-C'])
def test_reproducibility_and_no_future(model):
    book,f=toy()
    config=dict(lookback=365,prior=5,scale=1,half_life=90,adaptation=.5)
    first=forecast([f],book,model,config,12)
    assert first==forecast([f],book,model,config,12)
    f2={**f,'id':'later','start':30,'end':40}
    assert forecast([f,f2],book,model,config,12)[:1]==first
    book['past']['end']=11
    with pytest.raises(ValueError):forecast([f],book,model,config,12)


def test_legacy_adapter_preserves_original_ballot_summaries():
    features=[dict(id=str(i),type='poi') for i in range(24)]
    dev=[dict(wallets=56,total_vp=.7,threshold=.25)]
    pred=legacy_forecast(features,{},17,dev)
    original=simulate(Config(seed=17))
    for p,o in zip(pred,original):
        assert p['yes']==pytest.approx(o['yes'])
        assert p['no']==pytest.approx(o['no'])
        assert p['total_vp']==pytest.approx(o['participating_vp'])
        assert p['passed']==o['passed']


def test_diagnostic_units_and_thresholds():
    rows=[dict(type='poi',**measure([40,35,25],[1,1,0],30)) for _ in range(30)]
    scores=score(rows,rows,rows)
    assert all(scores[k]==0 for k in ('MH1','MH2','MH3','MH4','MH5','MH6','MH7'))
    assert diagnostic([],rows)['MH6']!=diagnostic([],rows)['MH6']


def test_mh6_excludes_zero_vp_in_both_denominators():
    pivotal=dict(type='poi',**measure([60,40],[1,0],50))
    empty=dict(type='poi',**measure([],[],50))
    assert pivotal['withdrawal']
    assert diagnostic([pivotal,empty],[pivotal])['MH6']==0
    assert diagnostic([pivotal],[pivotal,empty])['MH6']==0


def test_exact_qc1_is_distinct_from_source_vp_rounding():
    import math
    assert math.floor(99.6+.5)>=100  # Production helper rounds winning VP.
    assert not decide(['99.6'],[],100)['passed']  # User-specified QC1/M0 does not.


def test_locked_resources_budget_and_unlimited_bound():
    from qc1_v2.sybil import allocation,max_effective,affordable_k
    for k in (1,2,4,8,16):
        assert sum(allocation(100,F(1,2),k))==100
        assert max_effective(100,100,F(1,4),k,1)==25
    assert max_effective(100,100,F(1,4),'unlimited',0)==100
    assert max_effective(100,100,F(1,4),'unlimited',F(1,2))==75
    assert affordable_k(16,3)==4
    assert affordable_k('unlimited',0)==1
    assert affordable_k('unlimited','unlimited')=='unlimited'

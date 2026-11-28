from dataclasses import replace
from fractions import Fraction as F
import numpy as np
import pytest
from qc1_research.core import (ALPHAS, Config, aggregate, decide, latest_votes,
                               metrics, participation_probability, simulate, split_resource)


@pytest.mark.parametrize('alpha,k', list(zip(ALPHAS, [1, 2, 3, 4, 5, 10])))
def test_exact_boundary(alpha, k):
    assert decide([F(100,k)]*k, [], 100, alpha)['passed']
    assert not decide([100]*(k-1), [], 100, alpha)['passed']


def test_zero_tie_and_invalid():
    assert decide([1], [], 0, '1/10')['passed']
    assert not decide([], [], 0)['passed']
    assert not decide([100], [100], 0)['passed']
    for bad in ['nan', '-1', True]:
        with pytest.raises(ValueError):
            decide([bad], [], 10)
    with pytest.raises(ValueError):
        decide([1], [], 1, 0)


def test_alpha_one_and_monotonicity():
    rng = np.random.default_rng(123)
    for _ in range(150):
        y, n = rng.integers(0, 200, 10).tolist(), rng.integers(0, 200, 6).tolist()
        t = int(rng.integers(0, 2000))
        d = [decide(y, n, t, a) for a in ALPHAS]
        assert d[0]['passed'] == (sum(y) > sum(n) and sum(y) >= t)
        assert all(x['effective_yes'] >= z['effective_yes'] for x,z in zip(d,d[1:]))
        assert all(x['passed'] or not z['passed'] for x,z in zip(d,d[1:]))


def test_qc1_keeps_raw_majority():
    # A weight-cap over both sides would accept; QC1 must reject the raw No majority.
    assert not decide([40]*4, [200], 100, '1/4')['passed']


def test_metrics_known_values():
    m = metrics([1,1,1,1])
    assert m['hhi'] == .25 and m['gini'] == 0 and m['nakamoto'] == 3
    assert metrics([1])['nakamoto'] == 1
    assert metrics([0,0])['hhi'] is None
    assert metrics([0,0,3])['gini'] == pytest.approx(2/3)
    with pytest.raises(ValueError):
        metrics([-1,1])


@pytest.mark.parametrize('k', [1,2,4,8,16])
def test_split_conserves_vp_budget_and_linear_result(k):
    v,b = split_resource(83, 71, k, 9, 10, delegated_locked=13)
    assert sum(v)==83 and sum(b)==71
    assert v[0]>=13
    assert decide(v,[20],60)['passed'] == decide([83],[20],60)['passed']
    with pytest.raises(ValueError):
        split_resource(10,10,k,10,10)


def test_latest_no_delegation_double_count_no_future():
    messages = [dict(id='a',proposal='p',wallet='0xA',created=1,vp=100,components=[40,60]),
                dict(id='b',proposal='p',wallet='0xa',created=3,vp=120,components=[60,60])]
    retained = latest_votes(messages, 2)
    assert len(retained)==1 and sum(r['vp'] for r in retained)==100
    assert latest_votes(messages, 4)[0]['vp']==120
    # The total field already includes delegated components; no sum(total,components).
    assert sum(latest_votes(messages,4)[0]['components'])==120


def test_dynamic_resources_reproducibility_and_past_only():
    c=Config(alpha='1/3', wallets=16, seed=43)
    r=simulate(c)
    assert r==simulate(c)
    assert r==simulate(replace(c,rounds=48))[:24]
    assert all(x['resource_total']==pytest.approx(1) for x in r)
    assert all(x['budget_total']>=0 for x in r)
    assert all(x['budget_total']>=y['budget_total'] for x,y in zip(r,r[1:]))
    assert r[0]['budget_total']<=c.owners*c.budget-15*c.split_cost
    assert r[0]['owner_hhi']>=r[0]['wallet_hhi']
    assert participation_probability(.5,.2,0,.15,.1)>participation_probability(.5,.2,1,.15,.1)


def test_split_invariance_with_same_behavior_and_no_costs():
    c=Config(seed=7,reaction=0,learning=0,split_cost=0)
    a,b=simulate(c),simulate(replace(c,wallets=16))
    for x,y in zip(a,b):
        for field in ('yes','no','passed','budget_total','owner_hhi'):
            assert x[field]==y[field]


def test_undefined_denominators():
    c=Config(budget=0,split_cost=0)
    a=aggregate(simulate(c))
    assert a['success_per_attempt'] is None and a['success_per_opportunity'] is None


def test_structural_h3_fixed_ballots():
    # Attacker only adds Yes; if QC1 passes with owner, M0 passes too.
    for k in (1,2,4,8,16):
        for a in ALPHAS:
            attack=[F(140,k)]*k
            assert not decide([10]+attack,[80],100,a)['passed'] or decide([10]+attack,[80],100)['passed']


def test_collection_rejects_future_cutoff():
    import importlib.util
    from pathlib import Path
    from datetime import datetime,timezone
    spec=importlib.util.spec_from_file_location('qc1_collector',Path(__file__).resolve().parents[1]/'tools/collect_dao_live.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    now=datetime(2026,12,1,tzinfo=timezone.utc)
    module.validate_interval('2020-01-01T00:00:00+00:00','2026-11-30T00:00:00+00:00',now)
    with pytest.raises(ValueError):module.validate_interval('2020-01-01T00:00:00+00:00','2026-12-02T00:00:00+00:00',now)

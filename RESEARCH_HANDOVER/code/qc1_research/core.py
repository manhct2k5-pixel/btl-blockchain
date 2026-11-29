"""Exact QC1, concentration measures and a declared dynamic owner-level ABM."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from fractions import Fraction as F
import hashlib
import json
import math
import numpy as np

ALPHAS = ('1', '1/2', '1/3', '1/4', '1/5', '1/10')


def number(x):
    if isinstance(x, bool):
        raise ValueError('Boolean is not VP')
    try:
        return x if isinstance(x, F) else F(str(x))
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        raise ValueError('Expected finite number') from exc


def decide(yes, no, threshold, alpha='1'):
    yes, no = tuple(map(number, yes)), tuple(map(number, no))
    t, a = number(threshold), number(alpha)
    if t < 0 or not 0 < a <= 1 or any(v < 0 for v in yes + no):
        raise ValueError('Nonnegative VP/threshold and alpha in (0,1] required')
    effective = sum((min(v, a*t) for v in yes), F())
    y, n = sum(yes, F()), sum(no, F())
    return dict(passed=y > n and effective >= t, yes=y, no=n,
                effective_yes=effective, threshold_met=effective >= t, majority=y > n)


def split_resource(vp, budget, k, allocated_at, snapshot, delegated_locked=0):
    if type(k) is not int or k < 1 or allocated_at >= snapshot:
        raise ValueError('Split must precede snapshot; k is positive integer')
    v, b, locked = map(number, (vp, budget, delegated_locked))
    if min(v, b, locked) < 0 or locked > v:
        raise ValueError('Invalid resources')
    # Delegated rights fixed at snapshot cannot be reassigned as owned tokens.
    values = [(v-locked)/k for _ in range(k)]
    values[0] += locked
    return tuple(values), tuple(b/k for _ in range(k))


def latest_votes(records, cutoff):
    """Retain one message per proposal/wallet; never add components to total VP."""
    result = {}
    for r in records:
        if r['created'] > cutoff:
            continue
        key = (r['proposal'], r['wallet'].lower())
        if key not in result or (r['created'], r['id']) > (result[key]['created'], result[key]['id']):
            result[key] = r
    return list(result.values())


def metrics(values):
    x = np.array([float(v) for v in values], dtype=float)
    if np.any(~np.isfinite(x)) or np.any(x < 0):
        raise ValueError('Invalid VP')
    if len(x) == 0 or x.sum() == 0:
        return {k: None for k in ('gini', 'hhi', 'nakamoto', 'top1', 'top5', 'top10')}
    s = np.sort(x)
    shares = s[::-1]/s.sum()
    return dict(gini=float((2*np.dot(np.arange(1, len(s)+1), s)/(len(s)*s.sum()))-(len(s)+1)/len(s)),
                hhi=float(np.dot(shares, shares)),
                nakamoto=int(np.searchsorted(np.cumsum(shares), .5, side='right')+1),
                top1=float(shares[0]), top5=float(shares[:5].sum()), top10=float(shares[:10].sum()))


def ratio(n, d):
    return n/d if d else None


@dataclass(frozen=True)
class Config:
    alpha: str = '1'
    concentration: str = 'medium'
    wallets: int = 1
    seed: int = 0
    rounds: int = 24
    owners: int = 80
    participation: float = .7
    threshold: float = .25
    reaction: float = .15
    whale_cutoff: float = .1
    budget: float = 100.
    vote_cost: float = .05
    split_cost: float = .1
    learning: float = .1


def _stream(seed, name):
    s = int(hashlib.sha256(f'QC1-1:{seed}:{name}'.encode()).hexdigest()[:16], 16)
    return np.random.default_rng(s)


def participation_probability(base, effective_fraction, previous_pass, reaction, learning):
    return np.clip(base + reaction*(1-effective_fraction) + learning*(.5-previous_pass), .01, .99)


def simulate(c: Config):
    """One owner population evolves through rounds; CRN independent of mechanism.

    All VP is normalized to 1. One largest owner is manipulative only on
    exogenously harmful proposals. No real ownership or intent is inferred.
    """
    if c.concentration not in ('low', 'medium', 'high') or c.wallets not in (1, 2, 4, 8, 16):
        raise ValueError('Unsupported scenario')
    if (c.owners < 3 or c.rounds < 2 or not 0 < c.participation <= 1
            or not 0 <= c.threshold <= 1 or not 0 < float(number(c.alpha)) <= 1
            or min(c.budget, c.vote_cost, c.split_cost, c.reaction, c.learning, c.whale_cutoff) < 0):
        raise ValueError('Invalid config')
    rng = _stream(c.seed, 'resources')
    # Concentration is an experimental intervention, not empirically estimated ownership.
    whale = dict(low=.15, medium=.4, high=.7)[c.concentration]
    rest = rng.dirichlet(np.full(c.owners-1, 2.))*(1-whale)
    vp = np.r_[whale, rest]
    assert np.argmax(vp) == 0
    budget = np.full(c.owners, c.budget, dtype=float)
    # Aliases established before first snapshot, paid once from owner's budget.
    setup_cost = (c.wallets-1)*c.split_cost
    if setup_cost > budget[0]:
        raise ValueError('Split exceeds owner budget')
    budget[0] -= setup_cost
    a = float(number(c.alpha))
    cap = a*c.threshold
    effective_fraction = np.minimum(vp, cap)/vp if c.threshold else np.ones(c.owners)
    effective_fraction[0] = min(whale, c.wallets*cap)/whale if c.threshold else 1.
    pref = _stream(c.seed, 'preferences').random((c.rounds, c.owners))
    draws = _stream(c.seed, 'participation').random((c.rounds, c.owners))
    private_values = .3 + _stream(c.seed, 'utility').random(c.owners)
    previous = .5
    rows = []
    for r in range(c.rounds):
        normal = r % 2 == 0
        quality = .8 if normal else .2
        # Choices/turnout not observed by actors before their decisions.
        p = participation_probability(c.participation, effective_fraction, previous, c.reaction, c.learning)
        preferred_yes = pref[r] < quality
        preferred_yes[0] = bool(pref[r, 0] < quality) if normal else True
        # Expected expressive utility in abstract utility units, no perfect pivotal forecast.
        utility = private_values*(quality if normal else (1-quality)) - c.vote_cost
        active = (draws[r] < p) & (budget >= c.vote_cost) & (utility > 0)
        # Malicious owner chooses to attempt using pre-vote belief, never final tally.
        attempted = bool(not normal and active[0])
        budget[active] -= c.vote_cost
        if np.any(budget < -1e-10):
            raise AssertionError('Budget created/spent below zero')
        ymask, nmask = active & preferred_yes, active & ~preferred_yes
        weights = vp.copy()
        cast = weights[active]
        y, n = float(weights[ymask].sum()), float(weights[nmask].sum())
        contributions = np.minimum(weights, cap)
        contributions[0] = min(whale, c.wallets*cap)
        ey = float(contributions[ymask].sum())
        # Roundoff tolerance only for non-strict threshold, never for strict majority.
        def outcome(yy, nn, ee):
            return bool(yy > nn and (ee >= c.threshold or math.isclose(ee, c.threshold, abs_tol=1e-14, rel_tol=1e-14)))
        passed = outcome(y, n, ey)
        wy = whale if ymask[0] else 0.
        wn = whale if nmask[0] else 0.
        ec = contributions[0] if ymask[0] else 0.
        without = outcome(y-wy, n-wn, ey-ec)
        switched = outcome(y-wy+wn, n-wn+wy,
                           ey-ec+(contributions[0] if nmask[0] else 0.))
        is_whale = whale >= c.whale_cutoff
        pivotal = bool(is_whale and active[0] and (passed != without or passed != switched))
        # Common feasible-opportunity definition under linear voting, independent of alpha.
        m0_without = y-wy > n-wn and y-wy >= c.threshold
        feasible = bool(not normal and active[0] and not m0_without and y > n and y >= c.threshold)
        success = bool(attempted and passed and not without)
        wallet_vp = list(vp[active & (np.arange(c.owners) != 0)])
        if active[0]:
            wallet_vp += [whale/c.wallets]*c.wallets
        wm, om = metrics(wallet_vp), metrics(cast)
        rows.append(dict(round=r, normal=normal, passed=passed, baseline_without_owner=without,
                         dominance=pivotal, pivotal=pivotal,
                         whale_majority=bool(is_whale and active[0] and whale > cast.sum()/2),
                         threshold_dependency=bool(passed and y-wy < c.threshold and is_whale and ymask[0]),
                         attempted=attempted, feasible=feasible, manipulation=success,
                         threshold_failure=bool(y > n and not outcome(y, n, ey)), majority_failure=bool(y <= n),
                         normal_failure=bool(normal and not passed), participation=float(active.mean()),
                         participating_vp=float(cast.sum()), effective_yes=ey, yes=y, no=n,
                         wallet_hhi=wm['hhi'], owner_hhi=om['hhi'], wallet_nakamoto=wm['nakamoto'],
                         owner_nakamoto=om['nakamoto'], gini=wm['gini'], top1=wm['top1'],
                         budget_total=float(budget.sum()), resource_total=float(vp.sum()),
                         proposal_type='normal' if normal else 'harmful', data_kind='synthetic'))
        previous = float(passed)  # The next round alone observes the preceding outcome.
    return rows


def aggregate(rows):
    normal = [r for r in rows if r['normal']]
    harmful = [r for r in rows if not r['normal']]
    means = ('dominance', 'pivotal', 'whale_majority', 'threshold_dependency', 'threshold_failure',
             'majority_failure', 'participation', 'participating_vp', 'wallet_hhi', 'owner_hhi',
             'wallet_nakamoto', 'owner_nakamoto', 'gini', 'top1')
    out = {k: float(np.mean([r[k] for r in rows if r[k] is not None]))
           if any(r[k] is not None for r in rows) else None for k in means}
    out.update(normal_pass=ratio(sum(r['passed'] for r in normal), len(normal)),
               paralysis=ratio(sum(not r['passed'] for r in normal), len(normal)),
               manipulation=ratio(sum(r['manipulation'] for r in harmful), len(harmful)),
               success_per_opportunity=ratio(sum(r['manipulation'] and r['feasible'] for r in harmful), sum(r['feasible'] for r in harmful)),
               success_per_attempt=ratio(sum(r['manipulation'] for r in harmful), sum(r['attempted'] for r in harmful)),
               normal_n=len(normal), harmful_n=len(harmful), attempts=sum(r['attempted'] for r in harmful),
               opportunities=sum(r['feasible'] for r in harmful), final_budget=rows[-1]['budget_total'])
    return out

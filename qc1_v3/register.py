"""Lock the revised scope before running V3 outcomes. Never edit a prior lock."""
from .common import *
import shutil

def main():
    archive=ROOT/'artifacts/v3_superseded_design'
    archive.mkdir(parents=True,exist_ok=True)
    for p in (ROOT/'qc1_v3/protocol.json', OUT/'PREREGISTRATION_V3.json'):
        target=archive/(p.parent.name+'_'+p.name)
        if not target.exists(): shutil.copy2(p,target)
    protocol={
      'version':'V3-wallet-scope-2026-12-01',
      'scope':'Wallet voting power and DAO operation only; no ownership inference or wallet creation experiments.',
      'scope_change':'H3 replaced before V3 outcome experiments by robustness of H1 and H2. Prior incomplete design archived outside V3 deliverable.',
      'research_questions':['RQ1 concentration over verified 2020-2026 coverage','RQ2 effect on withdrawal pivotality','RQ3 operational pass loss','RQ4 existence of a feasible alpha region','RQ5 robustness across participation, concentration and type'],
      'hypotheses':{'H1':'relative reduction in whale withdrawal pivotal rate >=0.20', 'H2':'normal-proposal pass loss <=0.05 percentage fraction','H3':'H1 and H2 hold in every prespecified supported scenario'},
      'unit':'Proposal, wallet agents; seeds measure conditional Monte Carlo precision, not additional DAO observations.',
      'whale':'Largest observed participating wallet if share>=0.10; ties original ballot order. Fix identity before withdrawal. Sensitivity share cutoffs .05,.20 and all tied maxima.',
      'pivotality':'Full outcome differs after withdrawing the fixed whale ballot; retain other votes and threshold; all positive-total eligible proposals in denominator.',
      'data':'Inherit frozen V2 cards, no outcome-match selection. A and B separately; C descriptive/model development only. Missing 2020 and missing ownership/normal labels never imputed.',
      'mechanism':'Exact rational raw Yes>No and sum_yes min(VP_i,alpha*T)>=T. T=0 threshold no-op, strict majority still required. Production rounding checked separately.',
      'alphas':['1','1/2','1/3','1/4','1/5','1/10'],
      'continuous_analysis':'Exact full and withdrawal roots partition (0,1]; evaluate left-closed intervals plus alpha=1. Descriptive finite-population result, not new observations.',
      'model':'Observed-wallet conditional model from closed past only: beta-smoothed type/group participation and three-way choices with prior5, recency half-life180d; last observed VP, no added VP or agents. Features reuse V2 past-only arrays. Candidate calibrations odds scale .3,.6,1,1.4 on preceding year by mean normalized MH1-MH6 squared error; freeze before next year. No use of future or current ballots in prediction.',
      'temporal_validation':'Train closed before Jan1 year-1; calibrate year-1, test year, years2023-2026. Features prequentially update only from closed past; historical data previously inspected in V1/V2, not pristine holdout.',
      'validation_gate':'All MH1 VP distribution KS<=.2, MH2 Nakamoto KS<=.2, MH3 majority-wallet rate error<=.05, MH4 turnout KS<=.2, MH5 pass rate error<=.05, MH6 withdrawal rate error<=.05, MH7 same by types with >=30 each train/test; >=30 A/B selection/test and type support. No credit for input-conditioned variables.',
      'reform':'POI transition after2025-03-31T16:30:26.199Z by2025-04-11T03:07:40.822Z; exclude crossing proposals. Prior365d training, next365d post test. Freeze model at lower bound, predict post using known type,T,date only. Pre-mean and pre-OLS benchmarks; V2 B/C diagnostics retained separately with distinct task. ITS requires12 occupied months each side; no causal claim.',
      'scenario_design':'Conditional observed environments; concentration/turnout empirical terciles, full3x3 cells, empty cells unsupported, never synthesize combinations. 50 paired seeds initially. Response strengths0,.25,.5,1 and signs -1,+1 where nonzero: change log odds participation by sign*strength*(1-min(v,alpha*T)/v). Choice alignment probability strength/2 to current simulated leader. No entrant or VP reassignment. No response parameters claimed estimated.',
      'scenario_labels':'Historical normal labels unavailable. Operational all-proposal pass loss is proxy only. No synthetic normal labels asserted as observation; H2 and hence policy H3 remain unidentified.',
      'precision':'Pilot10 seeds810000+; final seeds820000+; N=max(50,ceil(10*(max paired MC halfwidth/.02)^2)), cap500; report cap and precision failures. Pilot independent of final. Reform50 seeds920000+.',
      'statistics':'5000 paired calendar-month cluster bootstrap replicates, Bonferroni simultaneous over6 alphas and2 constraints (12); sensitivity moving3-month blocks; report connected-wallet dependence. H1 score=.8*base_pivotal-new_pivotal; H2 proxy score=.05-(base_pass-new_pass). CI lower>=0 supports, upper<0 fails, otherwise insufficient. No real normal-label inference. Seed SD/CI measure MC only.',
      'metrics':'VP shares/HHI=sum(s_i^2), Gini=2*sum(i*x_sorted)/(n*sum(x))-(n+1)/n; Nakamoto=min k cumulative descending share>.5. Majority control=top1>.5; threshold dependency=passed,whaleYes,without cappedYes<T. Outcome retention=equal/M; approved retention=bothpass/basepass; pass loss=basepass/M-newpass/M; R=1-newpiv/basepiv undefined if basepiv=0.',
      'optimization':'Maximize worst-scenario R subject to L<=.05 and R>=.20; ties minimize pass loss then largest alpha. Separate historical proxy continuous census, conditional finite-grid scenarios, and validated policy. Unknown normal labels or failed gates =>insufficient_evidence, not no_feasible_alpha.',
      'sensitivity':'H1 targets.1,.2,.3; loss margins.025,.05,.1; whale cutoffs.05,.1,.2; type/year/terciles; response and seed; delegated fraction describe only if identifiable, no made-up ownership ledger.',
      'exploratory':'Exact historical intervals and response scenarios; fixed comparisons temporal reanalysis. No new QC1 field data.',
      'missing_data':'Unknown remains null. No delegation added to total vp; vp_by_strategy is a decomposition. Zero baseline rate => relative reduction null.',
      'scientific_basis':'Exact monotonicity proof; purpose-specific multi-pattern validation (Troost; Grimm); observed concentration/control (Goldberg/Schar; Appel/Grennan); partial-policy knowledge (Manski). Architecture is V3 synthesis, not attributed verbatim to a paper.'
    }
    lock=OUT/'PREREGISTRATION_V3.json'
    # Only the incomplete legacy lock may be superseded. Revised locks are immutable.
    if lock.exists() and load(lock).get('protocol',{}).get('version')==protocol['version']:
        assert load(ROOT/'qc1_v3/protocol.json')==protocol
        return
    dump(ROOT/'qc1_v3/protocol.json',protocol)
    dump(lock,dict(locked_at_utc=datetime.now(timezone.utc).isoformat(),publicly_registered=False,
        previously_inspected_data=True,protocol_sha256=sha(ROOT/'qc1_v3/protocol.json'),protocol=protocol,
        supersedes='Incomplete prior design archived in artifacts/v3_superseded_design; no V3 outcome files existed'))
    setup()
    dump(OUT/'logs/P0.json',{'status':'locked','protocol_sha256':sha(ROOT/'qc1_v3/protocol.json')})

if __name__=='__main__':main()

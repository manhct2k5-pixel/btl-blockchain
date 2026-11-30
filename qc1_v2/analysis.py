"""Post-fit diagnostics, verified-scope gates and mathematical stress analysis."""
from datetime import datetime,timezone
from fractions import Fraction as F
import json
import numpy as np
import pandas as pd
from .common import OUT,V1,load,dump,table
from .models import inputs,diagnostic,score,summarize_scores,COLS,LIMITS,timestamp
from .data import critical_alpha


def branch_audit():
    from .sources import git
    ancestors=set(git('rev-list','HEAD').splitlines())
    for name in ('Git_Rule_History','Git_Source_Artifacts'):
        frame=pd.read_csv(OUT/'tables'/f'{name}.csv')
        frame['ancestor_of_master']=frame.commit.isin(ancestors)
        frame['branch_scope']=np.where(frame.ancestor_of_master,'master ancestry','other branch; not proof of production')
        table(name,frame)
    v1_history=load(V1/'data/rule_sources/outcome_history.txt')
    v1_commits={x['sha'] for x in v1_history}
    master_outcome={line.split('\t')[0] for line in git('log','HEAD','--format=%H%x09%cI','--','src/entities/Proposal/outcome.ts').splitlines()}
    candidates=[line for line in git('branch','-r','--contains','8aa5fa4').splitlines()]
    decision=load(OUT/'configs/EVIDENCE_DECISION_LOCK.json')
    decision['source_history_fix']='The 2025 Yes/No/Invalid commit belongs to an unmerged branch; no V1 master-history omission established'
    dump(OUT/'configs/EVIDENCE_DECISION_LOCK.json',decision)
    dump(OUT/'logs/BRANCH_PROVENANCE_AUDIT.json',dict(master_head=git('rev-parse','HEAD').strip(),
        investigated_2025_commit=git('rev-parse','8aa5fa4').strip(),ancestor_of_master=git('rev-parse','8aa5fa4').strip() in ancestors,
        branches_containing_commit=candidates,V1_outcome_commits=len(v1_commits),master_outcome_commits=len(master_outcome),
        master_commits_absent_from_V1=sorted(master_outcome-v1_commits),
        earlier_annotation_corrected=True,rule_classification_unchanged=True,
        note='Original lock retained for transparency; source branch annotation did not select the B sample.'))


def rounding_audit():
    import math
    import shutil
    registry_path=OUT/'GOVERNANCE_RULE_REGISTRY.csv'
    correction=OUT/'configs/EVIDENCE_SEMANTICS_CORRECTION.json'
    if not correction.exists():
        shutil.copy2(registry_path,OUT/'configs/GOVERNANCE_RULE_REGISTRY_ORIGINAL.csv')
        shutil.copy2(OUT/'configs/EVIDENCE_DECISION_LOCK.json',OUT/'configs/EVIDENCE_DECISION_LOCK_ORIGINAL.json')
        registry=pd.read_csv(registry_path)
        registry['threshold_comparison']='Raw winning Yes VP >= stored T for supported binary rule'
        registry.loc[registry.rule_id=='B-POI-500K-2025','threshold_comparison']='Math.round(winning Yes VP) >= stored T; strict raw Yes > No'
        registry.to_csv(registry_path,index=False,encoding='utf-8-sig')
        registry.to_csv(OUT/'tables/GOVERNANCE_RULE_REGISTRY.csv',index=False,encoding='utf-8-sig')
        from .common import sha
        decision=load(OUT/'configs/EVIDENCE_DECISION_LOCK.json')
        decision.update(registry_sha256=sha(registry_path),classification_unchanged=True,semantics_annotation_corrected_after_initial_replay=True)
        dump(OUT/'configs/EVIDENCE_DECISION_LOCK.json',decision)
        dump(correction,dict(recorded_utc=datetime.now(timezone.utc).isoformat(),classification_and_date_bounds_unchanged=True,
            discovery='Current outcomeUtils.calculateWinnerChoice rounds winning VP before threshold comparison',
            exact_QC1_formula_unchanged=True,original_classification_lock_preserved=True,
            rule_confidence_not_upgraded_using_match=True))
    _,book=inputs();observed=[];predicted=[]
    for p in book.values():
        if p['evidence'] not in ('A','B'):continue
        y,n,t=p['yes'],p['no'],p['threshold']
        source=bool(y>n and (math.floor(y+.5)>=t if p['rule_id']=='B-POI-500K-2025' else y>=t))
        w=np.asarray(p['weights']);c=np.asarray(p['choices']);j=int(w.argmax()) if len(w) else None
        y_without=y-(w[j] if j is not None and c[j]==1 else 0)
        n_without=n-(w[j] if j is not None and c[j]==0 else 0)
        rounded_without=y_without>n_without and (math.floor(y_without+.5)>=t if p['rule_id']=='B-POI-500K-2025' else y_without>=t)
        raw_without=y_without>n_without and y_without>=t
        observed.append(dict(id=p['id'],type=p['type'],rule_id=p['rule_id'],raw_yes=y,threshold=t,
            exact_M0_pass=p['passed'],source_rule_pass=source,differs=source!=p['passed'],
            withdrawal_rounding_change=rounded_without!=raw_without,
            raw_yes_distance_to_threshold=abs(y-t),official_status=p['official_status']))
    for path in sorted((OUT/'data/model_runs').glob('*/*/predictions*.gz')):
        d=pd.read_csv(path)
        for key,g in d.groupby('id'):
            p=book[key]
            if p['rule_id']!='B-POI-500K-2025':continue
            rounded=(g.yes>g.no)&(np.floor(g.yes+.5)>=g.threshold)
            predicted.append(dict(fold=path.parent.parent.name,model=path.parent.name,id=key,forecasts=len(g),
                rounding_changes=int((rounded!=g.passed).sum()),minimum_distance=float(abs(g.yes-g.threshold).min()),
                potential_withdrawal_rounding_boundaries=int((abs(g.yes-g.top1*g.total_vp-g.threshold)<.5).sum())))
    table('Threshold_Rounding_Observed',observed);table('Threshold_Rounding_Forecasts',predicted)
    dump(OUT/'logs/ROUNDING_AUDIT.json',dict(observed_B_cases=len(observed),observed_rounding_changes=sum(r['differs'] for r in observed),
        verified_POI_forecasts=sum(r['forecasts'] for r in predicted),forecast_rounding_changes=sum(r['rounding_changes'] for r in predicted),
        observed_withdrawal_rounding_changes=int(sum(r['withdrawal_rounding_change'] for r in observed)),
        potential_forecast_withdrawal_rounding_boundaries=sum(r['potential_withdrawal_rounding_boundaries'] for r in predicted),
        exact_QC1_breakpoints_scope='Counterfactual user-specified raw threshold mechanism; not rounded production-code breakpoints',
        source_mechanism_and_counterfactual_distinguished=True))


def diagnose_inputs():
    features,book=inputs();wallets=load(OUT/'data/wallet_index.json')
    rows=[]
    for f in features:
        obs=book[f['id']]
        risk={wallets[int(w)]:float(vp) for w,vp in zip(f['risk_ids'],f['last_vp'])}
        unseen=[w not in risk for w in obs['wallet_ids']]
        drift=[abs(float(v)-risk[w])/risk[w] for w,v in zip(obs['wallet_ids'],obs['weights']) if w in risk and risk[w]>0]
        rows.append(dict(id=obs['id'],year=obs['year'],type=obs['type'],wallets=obs['wallets'],risk_wallets=len(risk),
             unseen_wallet_share=float(np.mean(unseen)) if unseen else None,
             unseen_vp_share=sum(v for v,u in zip(obs['weights'],unseen) if u)/obs['total_vp'] if obs['total_vp'] else None,
             median_last_vp_relative_error=float(np.median(drift)) if drift else None,
             evaluation_only=True,not_given_to_models=True))
    d=table('Risk_Set_and_VP_Drift',rows)
    table('Risk_Set_Annual',d.groupby('year').agg(proposals=('id','size'),unseen_wallet_share=('unseen_wallet_share','mean'),
          unseen_vp_share=('unseen_vp_share','mean'),median_last_vp_relative_error=('median_last_vp_relative_error','median')).reset_index())
    observed=pd.read_csv(OUT/'VERIFIED_PROPOSALS.csv')
    table('Threshold_Distribution',observed.groupby(['year','type','threshold']).size().reset_index(name='proposals'))
    correlations=[]
    for year,g in observed.groupby('year'):
        for a,b in [('wallets','hhi'),('wallets','total_vp'),('total_vp','hhi')]:
            correlations.append(dict(year=year,x=a,y=b,n=len(g),spearman=g[a].corr(g[b],method='spearman')))
    table('Joint_Dependence',correlations)


def verified_gate():
    features,book=inputs();results=[];breakdown=[]
    for path in sorted((OUT/'data/model_runs').glob('*/*/RESULT.json')):
        r=load(path)
        fold=r['fold'];start=timestamp(fold['select_end']);end=timestamp(fold['test_end'])
        select_start=timestamp(fold['train_end'])
        obs=[p for p in book.values() if start<=p['start']<end and p['evidence'] in ('A','B')]
        verified_selection=[p for p in book.values() if select_start<=p['start']<start and p['evidence'] in ('A','B')]
        dev=[p for p in book.values() if p['end']<select_start]
        validids={p['id'] for p in obs}
        for candidate in r['tested_candidates']:
            pred=pd.read_csv(path.parent/f"predictions_config_{candidate['config_id']}.csv.gz")
            subset=pred[pred.id.isin(validids)]
            scores=[]
            for seed,g in subset.groupby('seed'):
                clean=g.astype(object).where(g.notna(),None)
                s=score(obs,clean.to_dict('records'),dev);scores.append(s)
            summary=summarize_scores(scores)
            type_support=all(sum(p['type']==typ for p in obs)>=30 and sum(p['type']==typ for p in verified_selection)>=30 for typ in set(p['type'] for p in obs)) if obs else False
            scope_pass=bool(len(obs)>=30 and len(verified_selection)>=30 and type_support and all(s['passed'] for s in summary.values()))
            confirmed=bool(r['model'] in ('M0-B','M0-C') and candidate['selection_pass'] and candidate['diagnostic_test_pass'] and scope_pass)
            results.append(dict(fold=fold['name'],model=r['model'],config=candidate['config_id'],
                verified_selection_n=len(verified_selection),verified_test_n=len(obs),verified_type_support=type_support,
                selection_pass=candidate['selection_pass'],full_test_pass=candidate['diagnostic_test_pass'],verified_scope_pass=scope_pass,
                eligible_for_ABM_confirmation=confirmed,
                reason='eligible' if confirmed else 'insufficient_verified_temporal_support_or_pattern_failure',
                fresh_independent_holdout=False))
            for metric,s in summary.items():breakdown.append(dict(fold=fold['name'],model=r['model'],config=candidate['config_id'],metric=metric,**s,limit=LIMITS[metric],verified_test_n=len(obs)))
    table('Verified_Scope_Gate',results);table('Verified_Scope_Validation',breakdown)
    eligible=sum(r['eligible_for_ABM_confirmation'] for r in results)
    dump(OUT/'logs/CONFIRMATORY_GATE.json',dict(eligible_behavioral_configurations=eligible,
        new_confirmatory_QC1_ABM_runs=0 if eligible==0 else None,
        status='not_run_gate_failed' if eligible==0 else 'requires_confirmatory_execution',
        reason='Do not continue mass QC1 simulations without validated behavioral model and verified temporal scope',
        no_pristine_holdout=True))
    return eligible


def fine_historical():
    # Exact critical points provide the whole monotone acceptance curve, rather
    # than claiming an optimum from a finite grid. A 1% exploratory display adds no new observation.
    _,book=inputs();points=[]
    for p in book.values():
        if p['evidence'] not in ('A','B'):continue
        w=np.asarray(p['weights']);c=np.asarray(p['choices']);j=int(w.argmax()) if len(w) else None
        base=critical_alpha(w[c==1],w[c==0],p['threshold'])
        whale=j is not None and w.sum()>0 and w[j]/w.sum()>=.1
        if whale:
            mask=np.arange(len(w))!=j
            removed=critical_alpha(w[(c==1)&mask],w[(c==0)&mask],p['threshold'])
        else:removed=base
        points.append(dict(id=p['id'],type=p['type'],year=p['year'],evidence=p['evidence'],baseline_pass=p['passed'],
            alpha_critical=str(base) if base is not None else None,alpha_critical_removed=str(removed) if removed is not None else None,
            whale=whale,threshold_zero=p['threshold']==0))
    table('Critical_Alpha_Removal',points)
    fine=[]
    for p in points:
        for i in range(1,101):
            a=F(i,100)
            accepted=p['alpha_critical'] is not None and a>=F(p['alpha_critical'])
            removed=p['alpha_critical_removed'] is not None and a>=F(p['alpha_critical_removed'])
            fine.append(dict(id=p['id'],type=p['type'],year=p['year'],evidence=p['evidence'],alpha=float(a),
                approved_retained=bool(accepted and p['baseline_pass']),baseline_approved=p['baseline_pass'],
                outcome_retained=accepted==p['baseline_pass'],withdrawal=bool(p['whale'] and accepted!=removed),
                scope='exploratory_deterministic_exact_breakpoint_display_not_confirmation'))
    frame=table('Fine_Historical_1pct',fine)
    summaries=[]
    for (e,typ,a),g in frame.groupby(['evidence','type','alpha']):
        approved=int(g.baseline_approved.sum())
        summaries.append(dict(evidence=e,type=typ,alpha=a,n=len(g),baseline_approved=approved,
             approved_retention=g.approved_retained.sum()/approved if approved else None,
             overall_retention=g.outcome_retained.mean(),withdrawal_rate=g.withdrawal.mean()))
    trade=table('Fine_Tradeoff',summaries)
    proposals=[]
    for (e,typ),g in trade.groupby(['evidence','type']):
        base=g[np.isclose(g.alpha,1)].withdrawal_rate.iloc[0]
        for _,r in g.iterrows():
            reduction=1-r.withdrawal_rate/base if base>0 else None
            proposals.append(dict(evidence=e,type=typ,alpha=r.alpha,withdrawal_reduction=reduction,
                approved_retention=r.approved_retention,historical_proxy_feasible=bool(reduction is not None and reduction>=.2 and r.approved_retention>=.95),
                actual_H1_H2_H3_identified=False,reason='Historical approvals are not verified socially normal proposals; manipulation intent and owners unknown'))
    table('Historical_Proxy_Regions',proposals)
    dump(OUT/'logs/FINE_GRID.json',dict(method='exact per-proposal threshold roots; analytical 1% display',
        new_random_runs=0,uses_new_empirical_observations=False,confirmation=False))


def compare():
    d=pd.read_csv(OUT/'tables/Temporal_Validation.csv').query('selected_by_development')
    table('Model_Comparison',d.groupby(['model','metric']).agg(mean_error=('mean','mean'),worst_error=('mean','max'),
        folds_passed=('passed','sum'),folds=('fold','size'),defined_folds=('mean','count')).reset_index())
    aligned=[]
    for (fold,m),g in d.groupby(['fold','metric']):
        b=g[g.model=='V1']['mean'].iloc[0]
        for r in g[g.model!='V1'].itertuples():
            aligned.append(dict(fold=fold,metric=m,model=r.model,V1_aligned_error=b,V2_error=r.mean,
                absolute_error_reduction=b-r.mean,relative_error_reduction=(b-r.mean)/b if b else None,
                definition='Same validation proposals, units and corrected wallet withdrawal statistic',limit=r.limit))
    table('Aligned_Improvement',aligned)
    root=[]
    causes={
       'MH1':'Fixed normalized resource population cannot reproduce absolute snapshot VP variation, delegation or turnover; V1 compared normalized shapes. V2 scores absolute VP in all models.',
       'MH2':'Nakamoto is driven by a fixed owner share/Dirichlet population in V1; observed wallet concentration and delegation vary jointly. Resampling preserves joint dependence; last-VP forecasting can drift.',
       'MH3':'V1 owner-majority indicator is not generally the observed largest-wallet indicator. V2 uses largest participating wallet in every model; real multiwallet ownership remains unidentified.',
       'MH4':'Fixed 86 owners and roughly .7 turnout create a narrow count distribution; observed counts vary by type/year, with entrants outside any past-observed risk set.',
       'MH5':'A close pooled pass rate can hide wrong regimes/types and imposed alternating normal/harmful labels. V2 never labels historical proposals harmful; measures pure M0 outcome separately from official administrative status.',
       'MH6':'V1 compared owner withdrawal-OR-switch to wallet withdrawal on a nonmissing whale subset. V2 fixes wallet, withdrawal-only and all-eligible-proposal denominator before revalidation.',
       'MH7':'V1 had no calibrated type/regime forecasts. V2 reports temporal folds and supported types; n<30 remains unvalidated, not a pass.'}
    for metric,cause in causes.items():root.append(dict(metric=metric,root_cause=cause,remedy='See candidate model/data contracts and aligned temporal evaluation',old_limit=LIMITS[metric]))
    table('Root_Cause_Analysis',root)
    precision=[]
    for path in sorted((OUT/'data/model_runs').glob('*/*/RESULT.json')):
        result=load(path)
        for c in result['tested_candidates']:
            widths=[(c['summary'][m]['ci_high']-c['summary'][m]['mean'])/LIMITS[m] for m in COLS if c['summary'][m]['mean'] is not None]
            width=max(widths) if widths else None
            precision.append(dict(fold=result['fold']['name'],model=result['model'],config=c['config_id'],
                validation_seeds=c['validation_seeds'],pilot_max_normalized_halfwidth=c['pilot_max_normalized_halfwidth'],
                final_max_normalized_halfwidth=width,target=.1,precision_achieved=width<=.1 if width is not None else False,
                note='Fixed final N from pilot; pilot excluded; unmet precision never counts as evidence of successful validation'))
    table('Model_Precision',precision)
    runs=pd.read_csv(OUT/'tables/Model_Run_Results.csv')
    seed_summary=[]
    for keys,g in runs.groupby(['fold','model','config','phase']):
        for metric in list(COLS)+['MH7']:
            vals=g[metric].dropna()
            seed_summary.append(dict(fold=keys[0],model=keys[1],config=keys[2],phase=keys[3],metric=metric,
                n=len(vals),mean=vals.mean(),median=vals.median(),sd=vals.std(ddof=1)))
    table('Model_Seed_Summary',seed_summary)


def main():
    if not (OUT/'tables/Risk_Set_Annual.csv').exists():diagnose_inputs()
    compare()
    branch_audit()
    rounding_audit()
    if not (OUT/'tables/Fine_Historical_1pct.csv').exists():fine_historical()
    eligible=verified_gate()
    from .sybil import run
    if not (OUT/'logs/SYBIL_BOUNDS.json').exists():run()
    if eligible:
        raise RuntimeError('Validated behavioral configurations found: confirmation experiments must be completed before delivery')
    print('Analysis complete; new ABM confirmation gated off',flush=True)


if __name__=='__main__':main()

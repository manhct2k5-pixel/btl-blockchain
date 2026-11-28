import enrich as e
import json,hashlib,re,datetime
import pandas as pd
import numpy as np

def load(name):return pd.read_csv(e.ROOT/name,keep_default_na=False,low_memory=False)
def js(x):return json.dumps(x,ensure_ascii=False)
log=load('source_log.csv');states=[];errors=[]
for r in log.to_dict('records'):
    path=e.ROOT/r['raw_file'];assert path.exists()
    assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256'],path
    try:d=json.loads(path.read_text(encoding='utf-8'))
    except Exception:d=None
    state='success';error=''
    status=str(r['http_status'])
    if r['error']:state='transport_or_http_error';error=r['error']
    if isinstance(d,dict):
        if d.get('errors'):state='graphql_error';error=js(d['errors'])[:1000]
        elif d.get('_error'):state='transport_error';error=d['_error']
        elif d.get('error') or d.get('ok') is False:state='api_or_rpc_error';error=js(d.get('error',d))[:1000]
    elif isinstance(d,list) and d and all(isinstance(x,dict) and 'jsonrpc' in x for x in d):
        err=[x['error'] for x in d if x.get('error')]
        if err:state='rpc_error' if len(err)==len(d) else 'rpc_partial';error=js(err[:3])[:1000]
        elif any(x.get('result') is None for x in d):state='rpc_null_result'
    states.append(state);errors.append(error)
log['application_status']=states;log['application_error']=errors;log.to_csv(e.LOG,index=False)
props=pd.concat([load('proposal_metadata.csv'),load('recent/proposal_metadata.csv')],ignore_index=True)
votes=pd.concat([load('votes_recovered.csv'),load('recent/votes_recovered.csv')],ignore_index=True)
recon=load('proposal_reconciliation_updated.csv');s=json.loads((e.ROOT/'summary.json').read_text(encoding='utf-8'))
oldv=pd.read_csv(e.OLD/'data/raw/votes.csv',keep_default_na=False)
oldp=pd.read_csv(e.OLD/'data/raw/proposals.csv',keep_default_na=False)
oldmax=int(pd.to_datetime(oldv.Created,utc=True).max().timestamp())
active_ids=set(oldp.loc[oldp.Status.eq('active'),'Snapshot ID'])
active_v=votes[votes.snapshot_id.isin(active_ids)]
low_early=int((active_v.vp.le(5)&active_v.created.le(oldmax)).sum())
gap=pd.DataFrame([
 {'group':'closed_at_legacy_export','proposals':1669,'legacy_published_votes':101286,'legacy_observed_votes':52239,'legacy_gap':49047,'current_recovered_votes':int(recon.loc[recon.legacy_status.isin(['passed','enacted','rejected','finished']),'recovered_votes'].sum()),'small_votes_identified':49047,'interpretation':'Exact count and VP reconciliation; all missing votes have VP <= 5.'},
 {'group':'active_at_legacy_export','proposals':20,'legacy_published_votes':1638,'legacy_observed_votes':663,'legacy_gap':975,'current_recovered_votes':len(active_v),'small_votes_identified':low_early,'interpretation':'Small current votes timestamped by legacy max vote time are evidence, not an exact historical snapshot. Superseded messages were not recovered.'}])
gap.to_csv(e.ROOT/'legacy_gap_decomposition.csv',index=False)
pilotids=json.loads((e.ROOT/'pilot_ids.json').read_text(encoding='utf-8'))
recon[recon.snapshot_id.isin(pilotids)].to_csv(e.ROOT/'pilot_validation.csv',index=False)
gov=pd.DataFrame(json.loads((e.ROOT/'governance_collected.json').read_text(encoding='utf-8')))
bad=recon[recon.outcome_matches_official_status.astype(str).str.lower().eq('false')].merge(gov,on='snapshot_id',suffixes=('','_api'))
fields=['snapshot_id','governance_proposal_id','type','legacy_status','reconstructed_voting_outcome','status','passed_by','passed_description','rejected_by','rejected_description','updated_at']
bad[fields].to_csv(e.ROOT/'status_override_evidence.csv',index=False)
manual=bad.passed_by.notna()|bad.rejected_by.notna()
budgets=[]
for label in ['archive_budgets','current_budgets']:
    r=log.loc[log.label.eq(label)].iloc[0].to_dict();d=json.loads((e.ROOT/r['raw_file']).read_text(encoding='utf-8'))
    if isinstance(d,list):
        for item in d:budgets.append({'basis':label,'start_date':item['start_date'],'total_raw':item['total'],'category_percentages_json':js(item['category_percentages']),'source_url':r['url'],'source_raw_file':r['raw_file'],'retrieved_at_utc':r['retrieved_at_utc'],'limit':'budget plan, not allocation ledger or payment proof'})
pd.DataFrame(budgets).to_csv(e.ROOT/'budget_plan_observations.csv',index=False)
issues=load('unresolved_issues.csv');extra=[
 ('ALL','LEGACY_ACTIVE_GAP_NOT_FULLY_IDENTIFIED',f'975 gap in active proposals; {low_early} current low-VP votes before legacy max timestamp; remaining historical versions and capture-time differences unverified.'),
 ('ALL','HISTORICAL_SUPERSEDED_MESSAGES_NOT_RECOVERED','Snapshot messages query returned 0 in relevant 2023 window; recent message query works. No inference that old messages never existed.'),
 ('ALL','HISTORICAL_DELEGATION_EDGES_NOT_RECOVERED','Legacy The Graph endpoint failed. Published member/delegation observations have current, selected-voter scope only.'),
 ('ALL','NFT_RENTAL_PAYMENT_UNITS_UNVERIFIED','Retain raw integer price fields. MANA decimals was independently read as 18, but payment-token association for each sale/rental remains unverified.'),
 ('ALL','TIMELOCK_QUEUE_EVENTS_UNVERIFIED','Successful declared enacting transaction receipts do not identify queue time, cancellations or timelock durations.'),
 ('ALL','HISTORICAL_PRICE_ACCESS_LIMIT','CoinGecko public range failed with access restriction; Yahoo MANA-USD daily series recovered; intraday market-impact costs remain unobserved.')]
newissues=pd.DataFrame([{'snapshot_id':sid,'issue_code':code,'details':detail,'source_raw_file':''} for sid,code,detail in extra])
issues=pd.concat([issues,newissues],ignore_index=True).drop_duplicates(['snapshot_id','issue_code','details'])
issues.to_csv(e.ROOT/'unresolved_issues.csv',index=False)
checks={}
checks['unique_proposal_ids']=not props.snapshot_id.duplicated().any()
checks['unique_vote_ids']=not votes.vote_id.duplicated().any()
checks['unique_wallet_proposal_pairs']=not votes.duplicated(['snapshot_id','voter_normalized']).any()
checks['vote_proposal_links_valid']=set(votes.snapshot_id)<=set(props.snapshot_id)
checks['all_original_keys_recovered']=set(zip(oldv['Snapshot ID'],oldv.Member.str.lower()))<=set(zip(votes.snapshot_id,votes.voter_normalized))
for c in ['choice_index_valid','vp_matches_component_sum','vp_strategy_count_matches','within_snapshot_voting_window']:checks[c]=bool(votes[c].all())
checks['all_current_published_counts_match']=bool(recon.votes_match_current_snapshot.all())
checks['all_current_published_total_vp_match']=bool(recon.vp_match_current_snapshot.all())
checks['all_current_published_option_scores_match']=bool(recon.option_scores_match.all())
checks['legacy_closed_counts_and_vp_match']=s['closed_count_matches']==s['closed_vp_matches']==1669
inv=pd.read_csv(e.ROOT.parent/'audit_dao/inventory.csv')
checks['original_source_hashes_unchanged']=all(hashlib.sha256((e.ROOT.parent/r['file']).read_bytes()).hexdigest()==r['sha256'] for r in inv.to_dict('records'))
checks['archive_csv_hashes_identical']=all(hashlib.sha256(next(e.RAW.glob('transparency_archive_'+name+'_csv*')).read_bytes()).hexdigest()==hashlib.sha256((e.OLD/'data/raw'/f'{name}.csv').read_bytes()).hexdigest() for name in ['votes','proposals'])
checks['source_response_hashes_valid']=True
for d in [props,votes]:
    checks['provenance_paths_exist']=all((e.ROOT/p).exists() for p in d.source_raw_file)
assert all(checks.values()),checks
execs=load('execution_observations.csv');price=load('mana_usd_daily.csv');nft=load('nft_sales.csv');rent=load('land_rentals.csv')
ready=recon[recon.eligible_historical_outcome_conditional_on_code_version]
summary={**s,'validation':checks,'active_low_vp_identified_before_legacy_max_vote_time':low_early,
 'outcome_ready_binding':len(ready[~ready.type.isin(['poll','draft'])]),'status_mismatches_with_current_manual_fields':int(manual.sum()),
 'source_requests_logged':len(log),'raw_files':len(list(e.RAW.glob('*'))),'price_days':len(price),'nft_sales':len(nft),'rental_records':len(rent),
 'execution_links':len(execs),'unique_execution_transactions':execs.enacting_tx_declared.str.lower().nunique(),
 'execution_receipts_successful':int(execs.transaction_success.sum()),'execution_block_times_missing':int(execs.block_timestamp_utc.eq('').sum()),
 'retrieval_first_utc':log.retrieved_at_utc.min(),'retrieval_last_utc':log.retrieved_at_utc.max(),
 'orphan_recovered_vote_count':int(votes.loc[votes.snapshot_id.isin(set(oldv['Snapshot ID'])-set(oldp['Snapshot ID']))].shape[0]),
 'source_application_states':log.application_status.value_counts().to_dict()}
(e.ROOT/'validation.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,ensure_ascii=True,indent=2))

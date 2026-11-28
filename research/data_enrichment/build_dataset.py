"""Normalize downloaded evidence and reconcile observations; no simulation."""
import enrich as e
import json,re,hashlib,datetime
import pandas as pd
import numpy as np

def read(name):return json.loads((e.ROOT/name).read_text(encoding='utf-8'))
def raw(prefix):return json.loads(next(e.RAW.glob(prefix+'_*')).read_text(encoding='utf-8'))
def js(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def iso(x):return datetime.datetime.fromtimestamp(int(x),datetime.timezone.utc).isoformat() if x is not None else ''
def close(a,b):return bool(np.isclose(a,b,rtol=1e-9,atol=1e-6))

log=pd.read_csv(e.LOG,keep_default_na=False)
print('build: load provenance',flush=True)
provenance={}
meta_sources={};vote_sources={};gov_sources={}
for row in log.to_dict('records'):
    label=row['label']
    if not label.startswith(('space_metadata_','missing_metadata_','votes_batch_','governance_page_')):continue
    d=json.loads((e.ROOT/row['raw_file']).read_text(encoding='utf-8'))
    if d.get('errors'):continue
    pr={'source_url':row['url'],'retrieved_at_utc':row['retrieved_at_utc'],'source_raw_file':row['raw_file'],'source_sha256':row['sha256']}
    if label.startswith(('space_metadata_','missing_metadata_')):
        for p in d.get('data',{}).get('proposals',[]):meta_sources[p['id']]=pr
    elif label.startswith('votes_batch_'):
        for rows in d.get('data',{}).values():
            for v in rows:vote_sources[v['id']]=pr
    else:
        for g in d.get('data',[]):gov_sources[g['snapshot_id']]=pr

props=read('snapshot_proposals_collected.json'); pm={p['id']:p for p in props}
print('build: load proposals',len(props),flush=True)
votes=read('votes_collected.json');gov=read('governance_collected.json');gm={g['snapshot_id']:g for g in gov}
print('build: load votes',len(votes),flush=True)
archive=raw('transparency_archive_proposals_json');am={g['snapshot_id']:g for g in archive}
archive_log=log.loc[log.label.eq('transparency_archive_proposals_json')].iloc[0].to_dict()
blocks=read('ethereum_blocks_collected.json');bm={int(b['number'],16):b for b in blocks}
print('build: load blocks',len(blocks),flush=True)
oldv=pd.read_csv(e.OLD/'data/raw/votes.csv',keep_default_na=False);oldp=pd.read_csv(e.OLD/'data/raw/proposals.csv',keep_default_na=False)
oldkeys={(v['Snapshot ID'],v['Member'].lower()):v for v in oldv.to_dict('records')};oldids=set(oldp['Snapshot ID']);alloldids=set(oldv['Snapshot ID'])|oldids
for record in oldkeys.values():record['_created_unix']=int(datetime.datetime.fromisoformat(record['Created'].replace('Z','+00:00')).timestamp())
legacy_vote_ids=set(oldv['Snapshot ID'])
recent_dir=e.ROOT/'recent';recent_dir.mkdir(exist_ok=True)
SPLIT=1682899200 # 2023-05-01 00:00:00 UTC, aligns with source timestamps.
metadata=[]
for p in props:
    sid=p['id'];g=am.get(sid) or gm.get(sid) or {};b=bm.get(p['snapshot']);body_ids=re.findall(r'id=([0-9a-fA-F-]{36})',p['body'])
    row={'snapshot_id':sid,'governance_proposal_id':g.get('id',''),'governance_id_from_body':body_ids[-1] if body_ids else '',
       'space':p['space']['id'],'title':p['title'],'author':p['author'],'created':p['created'],'created_utc':iso(p['created']),
       'start':p['start'],'start_utc':iso(p['start']),'end':p['end'],'end_utc':iso(p['end']),
       'snapshot_block':p['snapshot'],'snapshot_network':p['network'],'snapshot_block_hash':b['hash'] if b else '',
       'snapshot_block_timestamp':int(b['timestamp'],16) if b else None,'snapshot_block_utc':iso(int(b['timestamp'],16)) if b else '',
       'snapshot_before_created':int(b['timestamp'],16)<=p['created'] if b else None,
       'choices_json':js(p['choices']),'voting_system':p['type'],'strategies_json':js(p['strategies']),
       'validation_json':js(p['validation']),'plugins_json':js(p['plugins']),'quorum':p['quorum'],'quorum_type':p['quorumType'],
       'scores_json':js(p['scores']),'scores_total':p['scores_total'],'scores_by_strategy_json':js(p['scores_by_strategy']),
       'scores_state':p['scores_state'],'snapshot_state':p['state'],'snapshot_votes':p['votes'],'proposal_ipfs':p['ipfs'],
       'governance_type':g.get('type',''),'required_to_pass':g.get('required_to_pass'),
       'governance_status_archive':am.get(sid,{}).get('status',''),'governance_status_current':gm.get(sid,{}).get('status',''),
       'governance_start_at':g.get('start_at',''),'governance_finish_at':g.get('finish_at',''),
       'governance_metadata_basis':'archive_2023_04_30' if sid in am else 'current_api' if sid in gm else 'unavailable',
       'in_legacy_proposals':sid in oldids,'in_legacy_votes':sid in legacy_vote_ids,
       'cohort':'historical' if p['created']<SPLIT else 'recent',**meta_sources[sid]}
    if sid in am:
        row.update(governance_source_raw_file=archive_log['raw_file'],governance_source_url=archive_log['url'],governance_retrieved_at_utc=archive_log['retrieved_at_utc'])
    elif sid in gov_sources:
        row.update({'governance_'+k:v for k,v in gov_sources[sid].items()})
    metadata.append(row)
md=pd.DataFrame(metadata);md[md.cohort.eq('historical')].to_csv(e.ROOT/'proposal_metadata.csv',index=False);md[md.cohort.eq('recent')].to_csv(recent_dir/'proposal_metadata.csv',index=False)
print('build: metadata written',len(md),flush=True)
vrows=[];version_conflicts=[]
for v in votes:
    sid=v['proposal']['id'];p=pm[sid];key=(sid,v['voter'].lower());old=oldkeys.get(key);choice=v['choice']
    valid=isinstance(choice,int) and 1<=choice<=len(p['choices'])
    label=p['choices'][choice-1] if valid else ''
    old_created=old['_created_unix'] if old else None
    changed=bool(old and (old['Choice #']!=choice or not close(old['Total VP'],v['vp']) or old_created!=v['created']))
    row={'vote_id':v['id'],'snapshot_id':sid,'governance_proposal_id':am.get(sid,gm.get(sid,{})).get('id',''),
      'voter':v['voter'],'voter_normalized':v['voter'].lower(),'created':v['created'],'created_utc':iso(v['created']),
      'choice_json':js(choice),'choice_index':choice if isinstance(choice,int) else None,'choice_label':label,
      'vp':v['vp'],'vp_by_strategy_json':js(v['vp_by_strategy']),'vp_state':v['vp_state'],'vote_ipfs':v['ipfs'],
      'is_new_wallet_proposal_vs_legacy':old is None,'legacy_choice_index':old['Choice #'] if old else None,
      'legacy_vp':old['Total VP'] if old else None,'legacy_created_utc':old['Created'] if old else '',
      'has_version_difference':changed,'choice_index_valid':valid,
      'vp_matches_component_sum':close(sum(v['vp_by_strategy']),v['vp']),
      'vp_strategy_count_matches':len(v['vp_by_strategy'])==len(p['strategies']),
      'within_snapshot_voting_window':p['start']<=v['created']<=p['end'],
      'cohort':'historical' if p['created']<SPLIT else 'recent',**vote_sources[v['id']]}
    vrows.append(row)
    if changed:version_conflicts.append(row)
vd=pd.DataFrame(vrows)
print('build: votes normalized',len(vd),flush=True)
vd[vd.cohort.eq('historical')].to_csv(e.ROOT/'votes_recovered.csv',index=False)
vd[vd.cohort.eq('recent')].to_csv(recent_dir/'votes_recovered.csv',index=False)
pd.DataFrame(version_conflicts).to_csv(e.ROOT/'vote_version_conflicts.csv',index=False)

history=pd.read_csv(e.ROOT/'rule_source_versions.csv',keep_default_na=False).sort_values('commit_date_utc')
history['timestamp']=[int(pd.Timestamp(x).timestamp()) for x in history.commit_date_utc]
history_records=history.to_dict('records')
def candidate_rule(p):
    candidates=[r for r in history_records if r['timestamp']<=p['end']]
    return candidates[-1] if candidates and p['created']<SPLIT else None

def calculate_outcome(p,g,r):
    if not r or g.get('required_to_pass') is None:return '',False
    text=next(e.RAW.glob('historical_rule_'+r['commit']+'_*')).read_text(encoding='utf-8')
    labels=[c.lower() for c in p['choices']];values=p['scores'];scores=dict(zip(labels,values))
    if len(labels)!=len(values) or len(labels)!=len(set(labels)):return '',False
    new_abstain=r['timestamp']>=1679081777
    candidates=[(i,c,values[i]) for i,c in enumerate(labels) if not(new_abstain and c=='abstain')]
    if not candidates:return '',False
    # Source before 2023-03-17 chooses first on ties; afterward chooses last.
    winner=max(candidates,key=lambda x:(x[2],x[0] if new_abstain else -x[0]))
    threshold=g.get('required_to_pass') or 0
    uses_threshold='minimumVotingPowerRequired' in text
    invalid='invalid question/options'
    invalid_rule='winnerChoice === invalidOption' in text
    if (uses_threshold and (winner[2]==0 or winner[2]<threshold)) or (invalid_rule and winner[1]==invalid):return 'REJECTED',True
    opts=sorted(labels);pairs=[]
    for expr in re.findall(r'sameOptions\(choices, (\[[^]]*\])',text):
        choices=re.findall(r"'([^']+)'",expr)
        if 'invalidOption' in expr:choices.append(invalid)
        pairs.append(sorted(choices))
    if 'DEFAULT_CHOICES' in text:pairs.append(sorted(['yes','no','abstain']))
    if 'YES_NO_OPTIONS' in text:pairs.append(['no','yes'])
    if opts in pairs:
        for yes,no in [('yes','no'),('accept','reject'),('for','against')]:
            if yes in scores and no in scores:return ('ACCEPTED' if scores[yes]>scores[no] else 'REJECTED'),True
    return 'FINISHED',True

agg=vd.groupby('snapshot_id').agg(recovered_votes=('vote_id','size'),recovered_vp=('vp','sum'),new_keys=('is_new_wallet_proposal_vs_legacy','sum'),bad_choice=('choice_index_valid',lambda s:int((~s).sum())),bad_components=('vp_matches_component_sum',lambda s:int((~s).sum())),bad_strategy_count=('vp_strategy_count_matches',lambda s:int((~s).sum())),outside_window=('within_snapshot_voting_window',lambda s:int((~s).sum())),pending_vp=('vp_state',lambda s:int(s.ne('final').sum())))
legacyagg=oldv.groupby('Snapshot ID').agg(legacy_observed_votes=('Member','size'),legacy_observed_vp=('Total VP','sum'))
vby={sid:d for sid,d in vd.groupby('snapshot_id')}
recon=[];rules=[];issues=[];choice_rows=[]
for row in md.to_dict('records'):
    sid=row['snapshot_id'];p=pm[sid];g=am.get(sid,gm.get(sid,{}));r=candidate_rule(p);a=agg.loc[sid].to_dict() if sid in agg.index else dict.fromkeys(list(agg),0)
    current=vby.get(sid,vd.iloc[:0]);totals=[float(current.loc[current.choice_index.eq(i+1),'vp'].sum()) for i in range(len(p['choices']))]
    option_match=len(totals)==len(p['scores']) and all(close(x,y) for x,y in zip(totals,p['scores']))
    for i,c in enumerate(p['choices']):choice_rows.append({'snapshot_id':sid,'choice_index':i+1,'choice_label':c,'recovered_vp':totals[i],'snapshot_score':p['scores'][i] if i<len(p['scores']) else None,'source_raw_file':row['source_raw_file']})
    outcome,supported=calculate_outcome(p,g,r)
    official=am.get(sid,{}).get('status','') if sid in am else gm.get(sid,{}).get('status','')
    expected='ACCEPTED' if official in ['passed','enacted'] else 'REJECTED' if official=='rejected' else 'FINISHED' if official=='finished' else ''
    hist_original_closed=sid in am and am[sid]['status']!='active'
    legacy=legacyagg.loc[sid].to_dict() if sid in legacyagg.index else {'legacy_observed_votes':0,'legacy_observed_vp':0}
    counts_match=a['recovered_votes']==p['votes'];vp_match=close(a['recovered_vp'],p['scores_total'])
    tally_ready=bool(counts_match and vp_match and option_match and not a['bad_choice'] and not a['bad_components'] and not a['bad_strategy_count'] and not a['outside_window'] and not a['pending_vp'] and p['state']=='closed' and p['scores_state']=='final')
    budget_dependency=bool(g.get('type')=='grant' and p['start']>=1672531200 and r and r['timestamp']>=1677516962 and outcome=='ACCEPTED')
    outcome_ready=bool(tally_ready and supported and expected and expected==outcome and hist_original_closed and row['snapshot_before_created'] is True and not budget_dependency)
    oldpub=am.get(sid,{})
    rec={'snapshot_id':sid,'governance_proposal_id':g.get('id',''),'cohort':row['cohort'],'type':g.get('type',''),
       'legacy_status':oldpub.get('status',''),'current_governance_status':gm.get(sid,{}).get('status',''),
       **legacy,'legacy_published_votes':oldpub.get('votes'),'legacy_published_vp':oldpub.get('scores_total'),
       **a,'snapshot_published_votes':p['votes'],'snapshot_published_vp':p['scores_total'],
       'votes_match_current_snapshot':counts_match,'vp_match_current_snapshot':vp_match,'option_scores_match':option_match,
       'recovered_small_vp_le5':int(current.vp.le(5).sum()),'recovered_large_vp_gt5':int(current.vp.gt(5).sum()),
       'votes_match_legacy_published':a['recovered_votes']==oldpub.get('votes') if oldpub else None,
       'vp_match_legacy_published':close(a['recovered_vp'],oldpub['scores_total']) if oldpub else None,
       'snapshot_block_verified':row['snapshot_before_created'],'historical_code_commit_candidate':r['commit'] if r else '',
       'historical_rule_code_verified':supported,'historical_production_deployment_verified':False,
       'reconstructed_voting_outcome':outcome,'official_status_as_voting_outcome':expected,
       'outcome_matches_official_status':outcome==expected if outcome and expected else None,
       'grant_budget_dependency_unverified':budget_dependency,'eligible_tally_reconstruction':tally_ready,
       'eligible_historical_outcome_conditional_on_code_version':outcome_ready,
       'eligible_strict_production_replay':False,'source_raw_file':row['source_raw_file'],'retrieved_at_utc':row['retrieved_at_utc']}
    recon.append(rec)
    if row['cohort']=='historical':
        rules.append({'snapshot_id':sid,'governance_proposal_id':g.get('id',''),'type':g.get('type',''),'choices_json':row['choices_json'],
         'snapshot_block':p['snapshot'],'network':p['network'],'strategies_json':row['strategies_json'],
         'required_to_pass_observed':g.get('required_to_pass'),'rule_code_candidate':r['commit'] if r else '',
         'rule_code_commit_date':r['commit_date_utc'] if r else '', 'rule_source_url':r['source_url'] if r else '',
         'rule_selection_basis':'latest repository change at/before voting end; production deployment not verified',
         'threshold_semantics':'winning non-abstain option VP must reach required_to_pass; affirmative VP strictly exceeds negative for recognized Boolean options' if r and r['timestamp']>=1679081777 else 'winning option VP threshold where present; strict affirmative majority for recognized Boolean options',
         'code_verified':supported,'deployment_verified':False,'snapshot_state_verified':bool(row['snapshot_before_created']),
         'metadata_source_raw_file':row['source_raw_file'],'governance_metadata_source_raw_file':row.get('governance_source_raw_file',''),
         'retrieved_at_utc':row['retrieved_at_utc']})
    reasons=[]
    if not g:reasons.append('GOVERNANCE_METADATA_UNAVAILABLE')
    if not counts_match:reasons.append('VOTE_COUNT_MISMATCH')
    if not vp_match:reasons.append('TOTAL_VP_MISMATCH')
    if not option_match:reasons.append('OPTION_VP_MISMATCH')
    if a['pending_vp']:reasons.append('PENDING_VP')
    if not row['snapshot_before_created']:reasons.append('SNAPSHOT_TIME_NOT_VERIFIED')
    if not r:reasons.append('HISTORICAL_CODE_NOT_ASSIGNED')
    if supported and expected and outcome!=expected:reasons.append('OUTCOME_STATUS_MISMATCH')
    if budget_dependency:reasons.append('GRANT_BUDGET_NOT_RECONSTRUCTED')
    if sid in am and am[sid]['status']=='active':reasons.append('LEGACY_ACTIVE_SNAPSHOT_NOT_FINAL')
    for reason in reasons:issues.append({'snapshot_id':sid,'issue_code':reason,'details':'See proposal_reconciliation_updated.csv and source files','source_raw_file':row['source_raw_file']})

rd=pd.DataFrame(recon);rd.to_csv(e.ROOT/'proposal_reconciliation_updated.csv',index=False)
pd.DataFrame(rules).to_csv(e.ROOT/'historical_rules.csv',index=False)
pd.DataFrame(choice_rows).to_csv(e.ROOT/'choice_reconciliation.csv',index=False)
for row in version_conflicts:issues.append({'snapshot_id':row['snapshot_id'],'issue_code':'LEGACY_CURRENT_VOTE_VERSION_DIFFERENCE','details':js({k:row[k] for k in ['vote_id','voter','legacy_created_utc','created_utc','legacy_choice_index','choice_index','legacy_vp','vp']}),'source_raw_file':row['source_raw_file']})
issues.extend([{'snapshot_id':'ALL','issue_code':'PRODUCTION_DEPLOYMENT_HISTORY_UNVERIFIED','details':'Repository commit times are not deployment times. No strict production replay certified.','source_raw_file':''},
 {'snapshot_id':'ALL','issue_code':'NONPARTICIPANT_POPULATION_MISSING','details':'Published members are selected from voters and current scores, not all eligible wallets at historical snapshots.','source_raw_file':''},
 {'snapshot_id':'ALL','issue_code':'BEHAVIORAL_PARAMETERS_UNOBSERVED','details':'Private utility, secret bribes, willingness to accept, wallet ownership clusters are not observed.','source_raw_file':''}])
pd.DataFrame(issues).to_csv(e.ROOT/'unresolved_issues.csv',index=False)
historical=rd[rd.cohort.eq('historical')];closed=rd[rd.legacy_status.isin(['rejected','passed','enacted','finished'])]
summary={'proposals_total':len(md),'proposals_historical':int(md.cohort.eq('historical').sum()),'proposals_recent':int(md.cohort.eq('recent').sum()),
 'votes_total':len(vd),'votes_historical_proposals':int(vd.cohort.eq('historical').sum()),'votes_recent_proposals':int(vd.cohort.eq('recent').sum()),
 'new_wallet_proposal_keys_total':int(vd.is_new_wallet_proposal_vs_legacy.sum()),'new_keys_historical':int(vd.loc[vd.cohort.eq('historical'),'is_new_wallet_proposal_vs_legacy'].sum()),
 'original_keys_recovered':len(oldkeys),'legacy_proposal_ids_recovered':len(alloldids & set(pm)),
 'orphan_metadata_recovered':len((set(oldv['Snapshot ID'])-oldids)&set(pm)),
 'version_differences':len(version_conflicts),'choice_differences':sum(r['legacy_choice_index']!=r['choice_index'] for r in version_conflicts),
 'vp_differences':sum(not close(r['legacy_vp'],r['vp']) for r in version_conflicts),
 'closed_legacy_proposals':len(closed),'closed_legacy_published_votes':int(closed.legacy_published_votes.sum()),
 'closed_recovered_votes':int(closed.recovered_votes.sum()),'closed_legacy_observed_votes':int(closed.legacy_observed_votes.sum()),
 'closed_filtered_small_votes':int(closed.recovered_small_vp_le5.sum()),
 'closed_count_matches':int(closed.votes_match_legacy_published.sum()),'closed_vp_matches':int(closed.vp_match_legacy_published.sum()),
 'tally_ready_all':int(rd.eligible_tally_reconstruction.sum()),'tally_ready_historical':int(historical.eligible_tally_reconstruction.sum()),
 'outcome_ready_conditional':int(rd.eligible_historical_outcome_conditional_on_code_version.sum()),
 'strict_production_replay_ready':0,'latest_proposal_created_utc':iso(md.created.max()),'latest_vote_created_utc':iso(vd.created.max()),
 'source_rule_versions':len(history),'snapshot_blocks_verified':int(md.snapshot_before_created.eq(True).sum()),
 'vote_vp_state':vd.vp_state.value_counts().to_dict(),'issues_by_code':pd.DataFrame(issues).issue_code.value_counts().to_dict()}
(e.ROOT/'summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps(summary,indent=2,ensure_ascii=True))

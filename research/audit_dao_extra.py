import audit_dao as a
from pathlib import Path
import pandas as pd
import numpy as np
import json, zipfile, hashlib
v,p,f=a.v,a.p,a.f; out=a.OUT; tables=a.tables
e={}
e['all_missing_raw']=v.isna().sum().to_dict()
e['matched_proposals']=v.loc[v['Snapshot ID'].isin(p['Snapshot ID']),'Snapshot ID'].nunique()
e['unmatched_wallets']=v.loc[~v['Snapshot ID'].isin(p['Snapshot ID']),'Member'].str.lower().nunique()
e['vp_below_one']=int((v['Total VP']<1).sum())
r=pd.read_csv(out/'proposal_reconciliation.csv')
e['count_totals']={'published':r.Votes.sum(),'observed_matched':r.observed_votes.sum(),'missing_relative_to_published':-r.votes_difference.sum()}
e['vp_diffs']={'positive':int((r.vp_difference>1e-6).sum()),'negative':int((r.vp_difference< -1e-6).sum()),'abs_quantiles':r.vp_difference.abs().quantile([.5,.9,.99,1]).to_dict()}
e['core_valid_votes']=len(a.m.loc[a.m['_merge'].eq('both')])
x=f.merge(v,on=['Snapshot ID','Member'],suffixes=('_final','_raw'),validate='one_to_one')
e['float_changes']={c:{'exact':int(x[c+'_final'].ne(x[c+'_raw']).sum()),'max_abs':float((x[c+'_final']-x[c+'_raw']).abs().max())} for c in ['Vote Weight','MANA VP','Total VP']}
e['stages']=[]
for k,d in tables.items():
    idc='Snapshot ID' if 'Snapshot ID' in d else 'proposal_id' if 'proposal_id' in d else None
    wc='Member' if 'Member' in d else 'voter' if 'voter' in d else None
    if wc and idc:
        e['stages'].append({'file':k,'votes':len(d),'proposals':d[idc].nunique(),'wallets':d[wc].str.lower().nunique(),'duplicate_keys':int(d.assign(_wallet=d[wc].str.lower()).duplicated([idc,'_wallet']).sum())})
old=tables['data/processed/votes_binary.csv']; oldids=set(old.proposal_id); newids=set(f['Snapshot ID'])
e['binary_old_only_ids']=list(oldids-newids);e['binary_new_only_ids']=list(newids-oldids)
e['binary_old_only_meta']=p.loc[p['Snapshot ID'].isin(oldids-newids)].to_dict('records')
rawc=v.assign(choice_clean=v.Choice.astype('string').str.strip().str.lower())
g=rawc.groupby('Snapshot ID').choice_clean.agg(lambda s:set(s.dropna()))
e['numeric_label_conflicts']=rawc.loc[((rawc.choice_clean.eq('yes'))&v['Choice #'].ne(1))|((rawc.choice_clean.eq('no'))&v['Choice #'].ne(2)),['Snapshot ID','Choice #','Choice']].value_counts().reset_index(name='count').to_dict('records')
e['final_observed_one_option']=int(f.groupby('Snapshot ID').choice_clean.nunique().eq(1).sum())
fc=f.groupby('Snapshot ID').agg(n=('Member','size'),vp=('Total VP','sum')).reset_index().merge(r,on='Snapshot ID')
e['final_internal_count_match']=int(fc.n.eq(fc.observed_votes).sum())
e['final_both_match']=int((fc.vp_match & fc.votes_difference.eq(0)).sum())
e['binding_final']={'proposals':f.loc[~f.Type.isin(['poll','draft']),'Snapshot ID'].nunique(),'votes':int((~f.Type.isin(['poll','draft'])).sum())}
e['weight']={}
for denom,label in [('observed_vp','observed'),('Total VP','published')]:
    z=v.merge(r[['Snapshot ID',denom]],on='Snapshot ID',suffixes=('','_denom'))
    ds=z[denom+'_denom'] if denom=='Total VP' else z[denom]
    delta=(z['Vote Weight']-100*z['Total VP']/ds).abs()
    e['weight'][label]={'max_abs':float(delta.max()),'within_1e_6':int(delta.le(1e-6).sum()),'n':len(z)}
price=tables['data/raw/MANA-USD.csv'].copy(); price['_date']=pd.to_datetime(price.Date,format='%m/%d/%Y',errors='coerce')
ohlc_bad=(price.High<price[['Open','Close','Low']].max(axis=1)) | (price.Low>price[['Open','Close','High']].min(axis=1))
e['price']={'min':str(price._date.min()),'max':str(price._date.max()),'missing_days':len(pd.date_range(price._date.min(),price._date.max()).difference(price._date)),'duplicate_dates':int(price._date.duplicated().sum()),'missing_by_column':price.isna().sum().to_dict(),'invalid_ohlc':int(ohlc_bad.sum())}
price_dates=set(price.loc[price.Close.notna(),'_date'])
e['votes_without_price']=int((~pd.to_datetime(v.Created,utc=True).dt.tz_localize(None).dt.normalize().isin(price_dates)).sum())
e['zip_matches']=[]
for zp in a.ROOT.rglob('*.zip'):
    with zipfile.ZipFile(zp) as z:
        for i in z.infolist():
            if i.is_dir():continue
            local=a.SRC/Path(*Path(i.filename).parts[1:]);data=z.read(i)
            e['zip_matches'].append({'name':i.filename,'exists':local.exists(),'same':local.exists() and hashlib.sha256(data).hexdigest()==a.digest(local)})
# Proposal diagnostics carry stable identifiers and source record positions.
r.insert(0,'proposal_source_record',np.arange(1,len(r)+1));r.to_csv(out/'proposal_reconciliation.csv',index=False)
# Compare original fields numerically with tolerance; serialization noise is not an edit.
e['raw_final_metadata_mismatch']={}
fm=f.merge(p,on='Snapshot ID',suffixes=('_f','_p'))
for c in ['Proposal ID','Type','Status','Threshold']:
    e['raw_final_metadata_mismatch'][c]=int(fm[c+'_f'].ne(fm[c+'_p']).sum())
literal=pd.read_csv(a.SRC/'data/raw/votes.csv',keep_default_na=False)
apparent=v.Choice.isna()
e['literal_na_choices']=literal.loc[apparent,['Snapshot ID','Member','Choice #','Choice']].assign(source_record=np.flatnonzero(apparent)+1).to_dict('records')
e['title_mismatch_count']=int(a.m.loc[a.m['_merge'].eq('both'),'Proposal Title'].ne(a.m.loc[a.m['_merge'].eq('both'),'Title']).sum())
a.m.loc[a.m['_merge'].eq('both') & a.m['Proposal Title'].ne(a.m['Title']),['source_record','Snapshot ID','Proposal Title','Title']].to_csv(out/'title_mismatches.csv',index=False)
e['thresholds_by_type']=p.groupby('Type').Threshold.agg(lambda s: sorted(s.unique().tolist())).to_dict()
e['final_binding_both_match']=int((fc.vp_match & fc.votes_difference.eq(0) & ~fc.Type.isin(['poll','draft'])).sum())
e['missing_price_rows']=price.loc[price.Close.isna()].astype(str).to_dict('records')
(out/'extra.json').write_text(json.dumps(e,ensure_ascii=False,indent=2,default=str),encoding='utf-8')
print(json.dumps(e,ensure_ascii=True,indent=2,default=str))

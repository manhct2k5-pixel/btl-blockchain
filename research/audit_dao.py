from pathlib import Path
import json, hashlib, zipfile
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'Decentraland/dao-delegation-replication-main/dao-delegation-replication-main'
OUT = ROOT / 'audit_dao'
OUT.mkdir(exist_ok=True)
def rel(p): return p.relative_to(ROOT).as_posix()
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
files = [p for p in (ROOT/'Decentraland').rglob('*') if p.is_file() and '.venv' not in p.parts and '.git' not in p.parts]
inventory = [{'file':rel(p),'bytes':p.stat().st_size,'sha256':digest(p)} for p in files]
pd.DataFrame(inventory).to_csv(OUT/'inventory.csv',index=False)
tables={}
profiles=[]
details=['# Hồ sơ dữ liệu được kiểm tra\n','Đếm dòng theo bản ghi CSV đã phân tích, không phải dòng văn bản; dòng dữ liệu 1 tương ứng bản ghi đầu tiên sau tiêu đề. Kiểu là kiểu pandas suy luận. Trùng toàn dòng tính số dòng dư sau lần xuất hiện đầu. Không mặc định dòng đọc được là dòng hợp lệ cho nghiên cứu.\n']
for p in sorted(SRC.rglob('*.csv')):
    if '.venv' in p.parts: continue
    d=pd.read_csv(p,low_memory=False); key=p.relative_to(SRC).as_posix(); tables[key]=d
    info={'file':key,'rows':len(d),'columns':len(d.columns),'duplicate_excess':int(d.duplicated().sum()),'bytes':p.stat().st_size}
    profiles.append(info)
    details += [f'## {key}\n',f'{len(d)} bản ghi; {len(d.columns)} cột; {info["bytes"]} byte; {info["duplicate_excess"]} dòng trùng toàn bộ.\n','| Trường | Kiểu | Thiếu | Số giá trị khác nhau | Phạm vi số / thời gian |\n|---|---|---:|---:|---|']
    for c in d:
        s=d[c]; span=''
        if pd.api.types.is_numeric_dtype(s) and len(s.dropna()): span=f'{s.min()} … {s.max()}'
        elif c.lower() in ['created','started','ended','date'] and len(s.dropna()):
            t=pd.to_datetime(s,utc=True,errors='coerce',format='mixed'); span=f'{t.min()} … {t.max()}; không phân tích được: {int((s.notna() & t.isna()).sum())}'
        details.append(f'| {c} | {s.dtype} | {s.isna().sum()} | {s.nunique()} | {span} |')
    details.append('')
(OUT/'profiles.md').write_text('\n'.join(details),encoding='utf-8')
pd.DataFrame(profiles).to_csv(OUT/'profiles.csv',index=False)
v=tables['data/raw/votes.csv']; p=tables['data/raw/proposals.csv']; f=tables['data/processed/votes_binary_final.csv']
stats={}
stats['profiles']=profiles
stats['raw_vote_counts']={c:int(v[c].nunique()) for c in ['Snapshot ID','Member']}
stats['proposal_status']=p.Status.value_counts(dropna=False).to_dict(); stats['proposal_type']=p.Type.value_counts(dropna=False).to_dict()
stats['vote_choices']=v.Choice.value_counts(dropna=False).to_dict()
stats['vote_columns']=list(v);stats['proposal_columns']=list(p)
stats['proposal_key_duplicates']={c:int(p.duplicated(c).sum()) for c in ['Snapshot ID','Proposal ID']}
stats['vote_key_duplicate_excess']=int(v.assign(wallet=v.Member.str.lower()).duplicated(['Snapshot ID','wallet']).sum())
stats['invalid_wallets']=int((~v.Member.fillna('').str.fullmatch(r'0x[0-9a-fA-F]{40}')).sum())
stats['vp_checks']={c:{'missing':int(v[c].isna().sum()),'non_numeric':int((v[c].notna() & pd.to_numeric(v[c],errors='coerce').isna()).sum()),'negative':int((pd.to_numeric(v[c],errors='coerce')<0).sum()),'zero':int((pd.to_numeric(v[c],errors='coerce')==0).sum())} for c in v if 'VP' in c}
m=v.assign(source_record=np.arange(1,len(v)+1)).merge(p,on='Snapshot ID',how='left',suffixes=('_vote','_proposal'),validate='many_to_one',indicator=True)
unmatched=m['_merge'].ne('both');stats['unmatched_votes']=int(unmatched.sum());stats['unmatched_ids']=int(m.loc[unmatched,'Snapshot ID'].nunique())
m.loc[unmatched].to_csv(OUT/'unmatched_raw_votes.csv',index=False)
parts=['MANA VP_vote','Names VP','LAND VP_vote','L1 Wearables VP','Delegated VP','Rental VP']
diff=m['Total VP_vote']-m[parts].sum(axis=1)
bad=~np.isclose(diff,0,rtol=0,atol=1e-6)
stats['vp_components']={'columns':parts,'mismatch_atol_1e_6':int(bad.sum()),'max_abs_diff':float(diff.abs().max())}
m.loc[bad].assign(vp_difference=diff[bad]).to_csv(OUT/'vp_components_mismatch.csv',index=False)
t=pd.to_datetime(m.Created,utc=True,errors='coerce',format='mixed'); start=pd.to_datetime(m.Started,utc=True,errors='coerce',format='mixed'); end=pd.to_datetime(m.Ended,utc=True,errors='coerce',format='mixed')
outside=(t<start)|(t>end)
stats['time_checks']={'invalid_created':int(t.isna().sum()),'before_start':int((t<start).sum()),'after_end':int((t>end).sum()),'invalid_windows':int((pd.to_datetime(p.Started,utc=True,format='mixed')>pd.to_datetime(p.Ended,utc=True,format='mixed')).sum())}
m.loc[outside].to_csv(OUT/'votes_outside_window.csv',index=False)
agg=v.groupby('Snapshot ID').agg(observed_votes=('Member','size'),observed_vp=('Total VP','sum'))
recon=p.merge(agg,on='Snapshot ID',how='left');recon['observed_votes']=recon.observed_votes.fillna(0);recon['observed_vp']=recon.observed_vp.fillna(0)
recon['vp_difference']=recon.observed_vp-recon['Total VP'];recon['votes_difference']=recon.observed_votes-recon.Votes
recon['vp_match']=np.isclose(recon.observed_vp,recon['Total VP'],rtol=1e-9,atol=1e-6)
stats['reconciliation']={'proposals_with_no_votes':int(recon.observed_votes.eq(0).sum()),'count_mismatches':int(recon.votes_difference.ne(0).sum()),'vp_mismatches':int((~recon.vp_match).sum()),'both_match':int((recon.vp_match & recon.votes_difference.eq(0)).sum()),'max_abs_vp_diff':float(recon.vp_difference.abs().max())}
recon.to_csv(OUT/'proposal_reconciliation.csv',index=False)
stats['final']={'votes':len(f),'proposals':int(f['Snapshot ID'].nunique()),'wallets':int(f.Member.str.lower().nunique()),'status':f.Status.value_counts().to_dict(),'type':f.Type.value_counts().to_dict(),'choices':f.Choice.value_counts().to_dict(),'duplicate_keys':int(f.duplicated(['Snapshot ID','Member']).sum())}
fids=f['Snapshot ID'].unique(); rfinal=recon[recon['Snapshot ID'].isin(fids)]
stats['final_reconciliation']={'vp_mismatches':int((~rfinal.vp_match).sum()),'count_mismatches':int(rfinal.votes_difference.ne(0).sum()),'no_threshold':int(rfinal.Threshold.isna().sum())}
stats['final_subset_raw']=len(f.merge(v.drop_duplicates(),on=list(v),how='inner'))
stats['summary_files']={k:d.to_dict('records') for k,d in tables.items() if len(d)<=20}
stats['choices_numeric_cross']=v.groupby(['Choice #','Choice']).size().reset_index(name='count').to_dict('records')
stats['zip_contents']=[]
for zp in ROOT.rglob('*.zip'):
    with zipfile.ZipFile(zp) as z:
        for i in z.infolist():
            if not i.is_dir(): stats['zip_contents'].append({'archive':rel(zp),'name':i.filename,'bytes':i.file_size})
(OUT/'results.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2,default=str),encoding='utf-8')
print(json.dumps({k:val for k,val in stats.items() if k not in ['profiles','summary_files','choices_numeric_cross','zip_contents','vote_choices']},ensure_ascii=True,indent=2))

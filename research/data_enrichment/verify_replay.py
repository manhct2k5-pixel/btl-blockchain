from pathlib import Path
import hashlib,subprocess,sys,json

ROOT=Path(__file__).resolve().parent
targets=[ROOT/name for name in ['proposal_metadata.csv','votes_recovered.csv','historical_rules.csv','proposal_reconciliation_updated.csv','recent/proposal_metadata.csv','recent/votes_recovered.csv','choice_reconciliation.csv','mana_usd_daily.csv','nft_sales.csv','land_rentals.csv','execution_observations.csv']]
def hashes():return {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in targets}
before=hashes()
for script in ['build_dataset.py','build_supporting.py','finalize.py','write_report.py']:
    print('Replay',script,flush=True)
    result=subprocess.run([sys.executable,str(ROOT/script)],capture_output=True,text=True,encoding='utf-8')
    if result.returncode:raise RuntimeError(result.stdout+'\n'+result.stderr)
after=hashes();assert before==after,{k:(before[k],after[k]) for k in before if before[k]!=after[k]}
(ROOT/'replay_verification.json').write_text(json.dumps({'network_requests_performed':False,'normalized_outputs_identical':True,'sha256':after},indent=2),encoding='utf-8')
print('Offline replay identical:',len(after),'data files',flush=True)

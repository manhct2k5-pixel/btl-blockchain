from pathlib import Path
import sys,json,time
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from dao_demo.adaptive import search,select,policy_replay
from dao_demo.engine import load_history,export_json

def run():
    out=ROOT/'artifacts/adaptive_governance';out.mkdir(exist_ok=True)
    start=time.perf_counter();frame=search();best=select(frame)
    frame.to_csv(out/'historical_all.csv.gz',index=False)
    best.to_csv(out/'best_by_type.csv',index=False)
    frame[frame.pareto].to_csv(out/'pareto.csv',index=False)
    select(frame[(frame.new_pass==0)&(frame.blocked_rate<=.05)]).to_csv(out/'strict_no_new.csv',index=False)
    frame.to_csv(ROOT/'dao_demo/data/adaptive_historical.csv.gz',index=False)
    validation=[];cases=[]
    for typ in ['poi','draft','governance']:
        cards=sorted([p for p in load_history() if p['type']==typ],key=lambda p:(p['start'],p['id']))
        cut=len(cards)*2//3;train=search(cards[:cut]);chosen=select(train)
        chosen=chosen[(chosen.scope==typ)&(chosen.L_budget==.02)]
        for row in chosen.itertuples():
            test=search(cards[cut:],betas=[row.beta],alphas=[row.alpha])
            g=test[(test.scope==typ)&(test.beta==row.beta)&(test.alpha==row.alpha)]
            if len(g):validation.append(dict(family=row.mechanism,train_n=cut,**g.iloc[0].to_dict()))
        for row in best[(best.scope==typ)&(best.L_budget==.02)].itertuples():
            cases+=policy_replay(cards,row.beta,row.alpha).assign(family=row.mechanism).to_dict('records')
    pd=__import__('pandas');pd.DataFrame(validation).to_csv(out/'temporal_validation.csv',index=False)
    pd.DataFrame(validation).to_csv(ROOT/'dao_demo/data/adaptive_validation.csv.gz',index=False)
    pd.DataFrame(cases).to_csv(out/'case_replays.csv',index=False)
    summary=dict(runtime_seconds=time.perf_counter()-start,rows=len(frame),best=best.to_dict('records'),
        provenance='All133 previously inspected gradeB cards; exploratory continuous-alpha search per prespecified beta; not independent confirmation.')
    (ROOT/'dao_demo/data/adaptive_summary.json').write_text(export_json(summary),encoding='utf-8')
    print(best[['scope','mechanism','beta','alpha_value','R','L','blocked','new_pass','genuine_relief','L_budget']].to_string(index=False),flush=True)
if __name__=='__main__':run()

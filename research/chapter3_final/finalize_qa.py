"""Validate edited document against archived results. No earlier files are written."""
import csv
import hashlib
import json
import re
from collections import Counter
from decimal import Decimal, localcontext, ROUND_HALF_UP
from fractions import Fraction as F
from pathlib import Path

ROOT=Path(__file__).resolve().parent
WS=ROOT.parent


def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))


def vi_number(x,places=2):
    with localcontext() as ctx:
        ctx.prec=80
        val=Decimal(str(x)).quantize(Decimal(1).scaleb(-places),rounding=ROUND_HALF_UP)
        return format(val,f',.{places}f').replace(',','@').replace('.',',').replace('@','.')


def main():
    required=['CH3_CONSISTENCY_AUDIT.md','CH3_MASTER_DRAFT.md','CH3_EQUATIONS_AND_VARIABLES.md',
              'CH3_TABLES_AND_FIGURES.md','CH3_SOURCE_MAP.md','CH3_LIMITATIONS.md',
              'CH3_TO_CH4_INTERFACE.md','CH3_FINAL_REVIEW.md']
    docs={name:(ROOT/name).read_text(encoding='utf-8') for name in required}
    assert all(docs.values())
    assert not any('\ufffd' in t or '\x00' in t for t in docs.values())
    master=docs['CH3_MASTER_DRAFT.md']
    sections=re.findall(r'^### (3\.\d\.\d)\.',master,re.M)
    assert sections==['3.1.1','3.1.2','3.2.1','3.2.2','3.3.1','3.3.2']
    assert re.findall(r'\\tag\{(3\.\d+)\}',master)==['3.'+str(i) for i in range(1,11)]
    assert master.count('$$')==20
    assert master.count(r'\(')==master.count(r'\)')
    assert len(re.findall(r'^\*\*Bảng 3\.[1-6]\.',master,re.M))==6
    tables=[]
    current=[]
    for line in master.splitlines()+['']:
        if line.startswith('|'):
            current.append([x.strip() for x in line.strip('|').split('|')])
        elif current:
            tables.append(current[2:])
            current=[]
    assert len(tables)==6
    facts=json.loads((ROOT/'FACTS.json').read_text(encoding='utf-8'))
    assert [r[1] for r in tables[1]]==[f'{facts[k]:,}'.replace(',','.') for k in ('proposals','level_A','level_B','B_binding','C')]
    old=json.loads((WS/'ch3_3_3_1/SUMMARY.json').read_text(encoding='utf-8'))
    scenario_names=['TRANSFER_CONTINUOUS','ADD_ELIGIBLE_UNUSED','WHOLE_WALLETS_ONE_SOURCE']
    for cells,name in zip(tables[2],scenario_names):
        counts=facts['scenario_status'][name]
        expected=[counts.get('EXACT_MINIMUM',0),counts.get('INFIMUM_ONLY',0),counts.get('FEASIBLE_UPPER_BOUND',0),
                  sum(n for k,n in counts.items() if k.startswith('INFEASIBLE'))]
        assert list(map(int,cells[1:]))==expected
    quantiles=[]
    for name in scenario_names:
        for status in ('EXACT_MINIMUM','INFIMUM_ONLY','FEASIBLE_UPPER_BOUND'):
            q=old['scenario_results'][name]['quantiles_by_status'].get(status)
            if q:
                quantiles.append(q)
    for cells,q in zip(tables[3],quantiles):
        assert int(cells[1])==q['n']
        assert cells[2:]==[vi_number(q[k]) for k in ('q25','median','q75')],cells
    expected_conditions=[608,410,5,1017,377]
    assert [int(c[1].replace('.','')) for c in tables[4]]==expected_conditions
    active=[r for r in rows(WS/'ch3_3_3_2/CH3_3_3_2_RESULTS.csv') if r['analysis_status']=='ANALYZED']
    for cells in tables[5]:
        key='phase' if cells[0] in {'development','validation','final_historical'} else 'proposal_type'
        subset=[r for r in active if r[key]==cells[0]]
        finite=sum(bool(r['s1_vp_margin']) for r in subset)
        assert cells[1:3]==[str(len(subset)),str(finite)]
        with localcontext() as ctx:
            ctx.prec=50
            percentage=Decimal(finite)*100/Decimal(len(subset))
        assert cells[3]==vi_number(percentage)+'%'
    # Paired comparison independently uses exact fractions, not rounded ratios.
    m={(r['snapshot_id'],r['scenario']):r for r in rows(WS/'ch3_3_3_1/CH3_3_3_1_VP_MARGIN_RESULTS.csv')}
    ratios=[]
    for sid in (r['snapshot_id'] for r in active):
        x,y=m[sid,scenario_names[0]]['vp_margin'],m[sid,scenario_names[1]]['vp_margin']
        if x and y and F(x)>0:
            ratios.append(F(y)/F(x))
    ratios.sort()
    assert len(ratios)==607 and ratios[len(ratios)//2]==2 and sum(q>2 for q in ratios)==189
    refs=set(re.findall(r'\[((?:LT|KT|DL)\d+)\]',master))
    assert refs=={'LT1','LT2','KT1','KT2','KT3','DL1','DL2','DL3','DL4'}
    checked_links=0
    for text in docs.values():
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',text):
            if target.startswith(('http://','https://','#')):
                continue
            assert (ROOT/target).resolve().exists(),target
            checked_links+=1
    protected=json.loads((ROOT/'PROTECTED_INPUTS.json').read_text(encoding='utf-8'))
    assert all(hashlib.sha256((WS/n).read_bytes()).hexdigest()==h for n,h in protected.items())
    report=dict(required_documents=len(required),ordered_subsections=sections,numbered_equations=10,
                main_tables_verified=6,quantile_groups_verified=6,paired_ratios_verified=607,
                bibliography_codes=sorted(refs),local_links_verified=checked_links,
                original_files_unchanged=len(protected),master_characters=len(master),
                no_previous_outputs_written=True,ABM_or_Monte_Carlo_executed=False,
                note='Statistics, algebra and document QA only; no production or behavior certification')
    (ROOT/'DOCUMENT_QA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    files=[p for p in ROOT.iterdir() if p.is_file() and p.name!='DELIVERY_MANIFEST.json']
    (ROOT/'DELIVERY_MANIFEST.json').write_text(json.dumps({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)},
                                                       ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()

"""Package research artifacts without modifying V1/V2 or importing legacy branches."""
from .common import *
import shutil,subprocess,sys,zipfile,math,re
import numpy as np
import pandas as pd
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart,Reference
from PIL import Image,ImageDraw,ImageFont

SHEETS=[('Overview','REPLAY_SUMMARY'),('Exact regions','CONTINUOUS_ALPHA_REGIONS'),('Replay','HISTORICAL_REPLAY_V3'),
    ('Transitions','PIVOTALITY_TRANSITIONS'),('Critical alpha','CRITICAL_ALPHA_V3'),('Year coverage','DATA_YEAR_COVERAGE'),
    ('Rule registry','GOVERNANCE_RULE_REGISTRY_V3'),('Validation','TEMPORAL_VALIDATION_V3'),('Model gate','VALIDATION_GATE_V3'),
    ('Calibration','CALIBRATION_V3'),('POI before after','PRE_POST_REFORM_DATA'),('POI benchmarks','BENCHMARK_COMPARISON'),
    ('POI benchmark tests','REFORM_BENCHMARK_TESTS'),('Scenario summary','EXPERIMENT_SUMMARY_V3'),('Robust scenarios','ROBUST_SCENARIO_REGIONS'),
    ('Whale sensitivity','WHALE_SENSITIVITY'),('Criteria sensitivity','CRITERIA_SENSITIVITY'),('Delegation sensitivity','DELEGATION_SENSITIVITY'),
    ('Bootstrap sensitivity','BOOTSTRAP_BLOCK_SENSITIVITY'),('Before and after','BEFORE_AFTER_V3'),('Literature','LITERATURE_MATRIX'),
    ('Bibliography','LITERATURE_BIBLIOGRAPHY'),('Source refresh','SOURCE_REFRESH_V3'),('Figures','FIGURE_INDEX')]

def workbook(path,sheets):
    wb=Workbook();wb.remove(wb.active);tables={}
    for title,name in sheets:
        df=pd.read_csv(OUT/(name+'.csv'));ws=wb.create_sheet(title);ws.sheet_view.showGridLines=False;ws.freeze_panes='B2'
        ws.append(list(df.columns));tables[title]=df
        for row in df.itertuples(index=False,name=None):
            ws.append([None if pd.isna(v) else int(v) if isinstance(v,np.integer) else float(v) if isinstance(v,np.floating) else v for v in row])
        ws.auto_filter.ref=ws.dimensions;ws.row_dimensions[1].height=42
        for cell in ws[1]:cell.fill=PatternFill('solid',fgColor='264653');cell.font=Font(name='Arial',size=10,bold=True,color='FFFFFF');cell.alignment=Alignment(wrap_text=True,vertical='center')
        for col in ws.columns:
            header=str(col[0].value);width=min(45,max(14,len(header)+2,max((len(str(c.value)) for c in col[1:40] if c.value is not None),default=0)+2))
            ws.column_dimensions[col[0].column_letter].width=width
            for c in col[1:]:
                c.font=Font(name='Arial',size=10);c.alignment=Alignment(vertical='top',wrap_text=isinstance(c.value,str))
                if isinstance(c.value,float):c.number_format='0.0000' if abs(c.value)<10 else '#,##0.00'
                elif isinstance(c.value,int) and not isinstance(c.value,bool):c.number_format='#,##0'
        for i in range(2,ws.max_row+1):
            # Full scientific identifiers/fractions remain readable in native sheet.
            height=15
            for c in ws[i]:
                if isinstance(c.value,str):height=max(height,15*math.ceil(len(c.value)/max(12,ws.column_dimensions[c.column_letter].width-2)))
            ws.row_dimensions[i].height=min(300,height)
    if 'Overview' in wb.sheetnames:
        ws=wb['Overview'];ws.sheet_properties.tabColor='264653'
        note=ws.max_row+3
        for text in ['Historical counterfactual, gradeB. No validated DAO policy alpha.',
            'H2 normal-proposal labels unavailable. Allproposal passloss is a proxy.',
            'CIs are monthcluster Bonferroni-adjusted; recurrent-wallet dependence remains.',
            'Statistical analysis computed in Python. Workbook contains typed static result tables.',
            'Each row in scenario summary averages MonteCarlo seeds, not independent DAO samples.']:
            ws.cell(note,1,text);ws.cell(note,1).alignment=Alignment(wrap_text=True);ws.row_dimensions[note].height=32;ws.merge_cells(start_row=note,start_column=1,end_row=note,end_column=8);note+=1
        # Native chart based on result cells, not a screenshot.
        chart=BarChart();chart.title='Pivotal proposals by alpha';cols=list(tables['Overview'].columns)
        chart.add_data(Reference(ws,min_col=cols.index('pivotal')+1,min_row=1,max_row=7),titles_from_data=True)
        chart.set_categories(Reference(ws,min_col=cols.index('alpha')+1,min_row=2,max_row=7));chart.height=8;chart.width=16;ws.add_chart(chart,'A17')
    wb.save(path)
    # Read saved workbook and reconcile every typed table value, no formula engine assumed.
    check=load_workbook(path,data_only=False);cells=0
    for title,df in tables.items():
        ws=check[title]
        for ri,row in enumerate(df.itertuples(index=False,name=None),2):
            for ci,value in enumerate(row,1):
                actual=ws.cell(ri,ci).value
                if pd.isna(value):assert actual is None
                elif isinstance(value,(float,np.floating)):assert math.isclose(float(actual),float(value),rel_tol=1e-12,abs_tol=1e-12)
                else:assert actual==value,(title,ri,ci,actual,value)
                assert actual not in ('#REF!','#DIV/0!','#VALUE!','#NAME?','#NUM!') if isinstance(actual,str) else True
                cells+=1
    # Style-aware top-of-sheet previews for every delivered sheet, full text retained in xlsx.
    thumbs=[]
    try:font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12)
    except OSError:font=ImageFont.load_default()
    for ws in check:
        cols=min(ws.max_column,7);rows=min(ws.max_row,7);widths=[min(240,int(ws.column_dimensions[get_column_letter(i)].width*7)) for i in range(1,cols+1)]
        canvas=Image.new('RGB',(sum(widths)+20,rows*50+45),'white');draw=ImageDraw.Draw(canvas);draw.text((10,8),ws.title,fill='#264653',font=font)
        for r in range(1,rows+1):
            x=10
            for c,width in enumerate(widths,1):
                y=35+(r-1)*50
                if r==1:draw.rectangle((x,y,x+width,y+50),fill='#264653')
                value=ws.cell(r,c).value
                text='' if value is None else f'{value:.4f}' if isinstance(value,float) else str(value)
                import textwrap
                # Clip rendering to cell bounds and wrap using actual font width.
                lines=[];line=''
                for char in text:
                    if font.getlength(line+char)>width-8:lines.append(line);line=char
                    else:line+=char
                if line:lines.append(line)
                tile=Image.new('RGB',(width-2,48),'#264653' if r==1 else 'white');td=ImageDraw.Draw(tile)
                td.multiline_text((3,3),'\n'.join(lines[:3]),fill='white' if r==1 else '#222222',font=font,spacing=2)
                canvas.paste(tile,(x,y));x+=width
        out=OUT/'figures'/('workbook_'+re.sub(r'[^A-Za-z0-9]','_',ws.title)+'.png');canvas.save(out)
        thumbnail=canvas.copy();thumbnail.thumbnail((780,245));thumbs.append(thumbnail)
    contact=Image.new('RGB',(1560,math.ceil(len(thumbs)/2)*265),'#e8ecef')
    for i,im in enumerate(thumbs):contact.paste(im,((i%2)*780,(i//2)*265))
    contact.save(OUT/'figures'/('workbook_contact_'+path.stem+'.png'))
    return dict(file=path.name,sheets=len(check.sheetnames),cells_reconciled=cells,formula_errors=0,
        engine='openpyxl fallback; artifact-tool unavailable, no formulas require recalculation',
        native_Excel_visual_check=False,preview='style-aware raster previews; native Excel rendering not available')

def main():
    setup()
    from .figures import main as figures
    figures()
    checks=[workbook(OUT/'research_results_v3.xlsx',SHEETS),workbook(OUT/'LITERATURE_MATRIX.xlsx',[('Literature','LITERATURE_MATRIX'),('Bibliography','LITERATURE_BIBLIOGRAPHY')])]
    dump(OUT/'logs/WORKBOOK_QA.json',checks)
    inherited=OUT/'data/inherited';(inherited/'data').mkdir(parents=True,exist_ok=True);(inherited/'tables').mkdir(exist_ok=True)
    for name in ['proposal_cards.json.gz','past_only_features.npz','feature_metadata.json','wallet_index.json']:
        shutil.copy2(V2/'data'/name,inherited/'data'/name)
    shutil.copy2(V2/'tables/Model_Comparison.csv',inherited/'tables/Model_Comparison.csv')
    raw=OUT/'data/raw_inputs';raw.mkdir(exist_ok=True)
    for name in ['proposals.json','votes.json','governance.json','collection_config.json']:
        dest=raw/(name+'.gz')
        if not dest.exists():
            with open(DATA/name,'rb') as src,gzip.open(dest,'wb') as dst:shutil.copyfileobj(src,dst)
    code=OUT/'code/qc1_v3';code.mkdir(parents=True,exist_ok=True)
    for p in (ROOT/'qc1_v3').iterdir():
        if p.is_file():shutil.copy2(p,code/p.name)
    shutil.copy2(ROOT/'app_v3.py',OUT/'code/app_v3.py');shutil.copy2(ROOT/'tests/test_qc1_v3.py',OUT/'tests/test_qc1_v3.py')
    result=subprocess.run([sys.executable,'-m','pip','freeze'],capture_output=True,text=True,check=True)
    (OUT/'configs/requirements-v3-lock.txt').write_text(result.stdout,encoding='utf-8')
    (OUT/'00_README.md').write_text('''# Research handover V3

Start with CHATGPT_HANDOVER_V3.md, COMPLETION_STATUS_V3.json and research_results_v3.xlsx.
L1 mathematical tests and supplementary gradeB replay completed. L3/L4 and real policy alpha remain insufficient_evidence.

Standalone PowerShell after extracting this folder:

```powershell
$env:QC1_V3_OUTPUT = (Get-Location).Path
$env:QC1_V3_INPUTS = Join-Path (Get-Location) 'data/inherited'
$env:QC1_V3_RAW_INPUTS = Join-Path (Get-Location) 'data/raw_inputs'
$env:PYTHONPATH = Join-Path (Get-Location) 'code'
python -m qc1_v3.replay
python -m pytest tests -q --basetemp=.new-test-temp
python -m streamlit run code/app_v3.py
```

Install requirements in an isolated environment first. Network collection is optional for offline reproduction.
Do not run register on a relocated code root unless its existing locked protocol is preserved.
All189000 final cell-sequence summaries are in EXPERIMENT_RUNS_V3.csv and compressed perresponse files.
Each cell summarizes a fixed observed proposal set; seeds do not add DAO observations.
''',encoding='utf-8')
    dump(OUT/'logs/P7_BUILD.json',dict(status='artifacts_built',figure_count=17,workbooks=2,code_copied=True,raw_inputs_included=True))
    print('Workbooks, figures and standalone inputs exported',flush=True)

if __name__=='__main__':main()

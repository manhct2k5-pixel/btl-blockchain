# Research handover V3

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

"""Recompute every main cell plus independent coverage of each sensitivity branch."""
from dataclasses import replace
from datetime import datetime,timezone
import json
import math
import pandas as pd
from .core import Config,aggregate,simulate
from .pipeline import ROOT,OUT,DATA,dump,load,sha


def main():
    cfg=Config(**load(OUT/'configs/FITTED_PARAMETERS.json')['config'])
    checked=0;differences=[]
    for branch in ('main','participation_low','participation_high','reaction_zero','reaction_high',
                   'whale_cutoff_20','whale_cutoff_50','rounds_12','rounds_48'):
        run=load(OUT/'logs'/f'{branch}_execution.json')
        seeds=run['seeds'] if branch=='main' else run['seeds'][:1]
        for seed in seeds:
            expected=load(OUT/'data'/branch/f'seed_{seed}.json')['runs']
            for row in expected:
                c=replace(cfg,alpha=row['alpha'],concentration=row['concentration'],wallets=row['wallets'],seed=seed,**run['changes'])
                actual=aggregate(simulate(c))
                for key,value in actual.items():
                    ref=row[key]
                    equal=(value is None and ref is None) or (value==ref)
                    if not equal:differences.append(dict(branch=branch,seed=seed,alpha=c.alpha,k=c.wallets,field=key,expected=ref,actual=value))
                checked+=1
        print('reproduced',branch,checked,flush=True)
    checksums=load(OUT/'data/checksums_collected.json')
    corrupt=[name for name,digest in checksums.items() if sha(DATA/name)!=digest]
    result=dict(recomputed_main_runs=len(load(OUT/'logs/main_execution.json')['seeds'])*90,
                recomputed_total_cells=checked,mismatches=differences,raw_checksum_mismatches=corrupt,
                raw_files_verified=len(checksums),all_equal=not differences and not corrupt,
                method='Fresh core calls compared field by field with JSON checkpoints; all MAIN seeds, first seed each sensitivity branch',
                completed_utc=datetime.now(timezone.utc).isoformat())
    dump(OUT/'logs/REPRODUCIBILITY.json',result)
    if differences or corrupt:raise SystemExit(1)


if __name__=='__main__':main()

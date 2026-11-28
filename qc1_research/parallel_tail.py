"""Complete independent tail branches ahead of the sequential checkpoint reader."""
from concurrent.futures import ProcessPoolExecutor
from .core import Config
from .pipeline import OUT,load,run_grid


def main():
    cfg=Config(**load(OUT/'configs/FITTED_PARAMETERS.json')['config'])
    n=load(OUT/'configs/PILOT_DECISION.json')['selected_main_seeds']
    tasks=[('whale_cutoff_20',dict(whale_cutoff=.2)),('whale_cutoff_50',dict(whale_cutoff=.5)),
           ('rounds_12',dict(rounds=12)),('rounds_48',dict(rounds=48))]
    with ProcessPoolExecutor(max_workers=4) as pool:
        futures=[pool.submit(run_grid,cfg,list(range(100000,100000+n)),name,changes,True) for name,changes in tasks]
        for f in futures:f.result()


if __name__=='__main__':main()

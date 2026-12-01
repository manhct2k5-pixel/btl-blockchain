"""Read the frozen, past-only V2 feature artifact without importing legacy models."""
import numpy as np
from .common import *

def inputs():
    folder=V2/'data';meta=load(folder/'feature_metadata.json');arrays=np.load(folder/'past_only_features.npz',allow_pickle=False)
    offsets=arrays['risk_offsets'];features=[]
    numeric=('last_vp','counts','trials','typecounts','typetrials','yescounts','abstaincounts','last_age','group','risk_ids')
    # npz indexing decompresses a full array on each access. Load each once;
    # per-target slices share that allocation rather than retaining full copies.
    flat={k:arrays[k] for k in numeric}
    for i,record in enumerate(meta):
        f={**record,**{k:flat[k][offsets[i]:offsets[i+1]] for k in numeric}}
        assert f['max_observed_end']<f['start']
        features.append(f)
    return features,{p['id']:p for p in cards()}

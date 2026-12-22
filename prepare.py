"""Optional rebuild from eight offline machine_learning Parquet files.
Usage: python prepare.py path/to/machine_learning
Source: https://huggingface.co/datasets/bvsam/cic-ids-2017/tree/70bac6246d99cf046186a02e1cce6883e2ffe7ea/machine_learning
"""
from pathlib import Path
import sys
import pandas as pd
import numpy as np
import pyarrow.parquet as pq

files = sorted(Path(sys.argv[1]).glob('*.csv.parquet'))
assert len(files)==8
parts=[]
for days,n in [(('Monday','Tuesday','Wednesday'),105000),(('Thursday',),22500),(('Friday',),22500)]:
    group=[p for p in files if p.name.startswith(days)]
    sizes=np.array([pq.ParquetFile(p).metadata.num_rows for p in group])
    # Proportional allocation by capture size. No labels enter the sampler.
    counts=np.diff(np.r_[0,np.rint(n*sizes.cumsum()/sizes.sum()).astype(int)])
    for p,k in zip(group,counts):
        f=pd.read_parquet(p)
        f.columns=f.columns.str.strip()
        print(p.name,len(f),k,flush=True)
        s=f.sample(n=int(k),random_state=1701).sort_index().copy()
        s['capture']=p.name.split('.pcap')[0]
        s['source_row']=s.index
        parts.append(s)
        del f
data=pd.concat(parts,ignore_index=True)
print(data.shape,data.Label.value_counts(),data.columns.tolist())
data.to_csv(Path(__file__).with_name('flows.csv.gz'),index=False,compression={'method':'gzip','compresslevel':2,'mtime':1})

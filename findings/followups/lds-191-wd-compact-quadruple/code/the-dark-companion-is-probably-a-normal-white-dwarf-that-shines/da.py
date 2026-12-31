"""Remove white dwarfs that Vincent et al. (2024) do not call hydrogen (DA), then count again."""
import numpy as np,pandas as pd
v={l.split('\t')[0].strip():l.split('\t') for l in open('vin.tsv')}; ids=[str(i) for i in pd.read_csv('ids.csv').source_id]; R=np.load('R2.npy'); t=np.array([v[i][1].strip() if i in v else '?' for i in ids]); pda=np.array([float(v[i][2] or 0) if i in v else np.nan for i in ids]); print('classes',pd.Series(t).value_counts().head(8).to_dict())
for f,o in (('z62.npy',.95),('z39.npy',.62)):
    z=np.load(f); da=(t=='DA')&(pda>.9); hi=z>=o; print(f,'as high as LDS 191 B: %d of %d; classes of those'%(hi.sum(),len(z)),pd.Series(t[hi]).value_counts().to_dict(),'| DA only: %d of %d, middle %.2f scatter %.2f, 95%% range %.2f to %.2f'%((hi&da).sum(),da.sum(),np.median(z[da]),1.4826*np.median(abs(z[da]-np.median(z[da]))),*np.percentile(z[da],[2.5,97.5])))

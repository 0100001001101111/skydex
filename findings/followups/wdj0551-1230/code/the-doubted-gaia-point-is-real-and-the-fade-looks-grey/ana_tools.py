import pandas as pd
S='2998557775919008384'
def load(f):
    d=pd.read_csv(f)
    for c in d.columns:
        if c.endswith(('time','flux','flux_error','_mag')): d[c]=pd.to_numeric(d[c],errors='coerce')
    return d[d.g_flux>0]

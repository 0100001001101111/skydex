import pandas as pd
r=pd.read_csv('refs.csv'); B='https://data.sdss.org/sas/dr20/spectro/boss/redux/v6_2_1/spectra/daily/lite/'
for f in ['spec-104529-60423-63050395027177683.fits']+r.spec_file.tolist():
    p=f.split('-'); print(f'{B}{int(p[1])//1000:03d}XXX/{int(p[1]):06d}/{p[2]}/{f}')

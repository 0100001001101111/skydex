"""All Gaia DR4 sources in the small sky cell (51 arcsec) of each star of G 9.0-9.9 within 6 deg of C -> br*.csv"""
from tap import tap
import pandas as pd
from concurrent.futures import ThreadPoolExecutor as T
tap("SELECT source_id,phot_g_mean_mag AS g FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(118.796,-43.876,6)) AND phot_g_mean_mag BETWEEN 9.0 AND 9.9",'starlist.csv',60)
L=pd.read_csv('starlist.csv').source_id.tolist()[:480]; C=5531530956541404672; L=[C]+[x for x in L if x!=C]; W=2**35; print(len(L))
def f(i): r=' OR '.join('source_id BETWEEN %d AND %d'%(x//W*W,x//W*W+W-1) for x in L[i::6]); return tap('SELECT source_id,ra,dec,phot_g_mean_mag AS g,parallax AS p,phot_g_n_obs AS n,visibility_periods_used AS vp FROM gaiadr4.gaia_source WHERE phot_g_mean_mag<18 AND ('+r+')','br%d.csv'%i,45)
with T(6) as p: print(list(p.map(f,range(6))))

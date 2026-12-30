# single Gaia RVS spectra and speeds of the 9 bright stars, G 203-47, 16 controls and nearby red dwarfs (templates)
import csv,os,time,requests
from concurrent.futures import ThreadPoolExecutor
from tap import tap
S={r['gaia_dr4']:r for r in csv.DictReader(open('src/systems.csv'))}; C={r['gaia_dr4']:r for r in csv.DictReader(open('src/companions.csv'))}; G={r['source_id']:r for r in csv.DictReader(open('gs.csv'))}; N={}
for r in csv.DictReader(open('nss.csv')):
    if r['semi_amplitude_primary'] or r['source_id'] not in N: N[r['source_id']]=r
f=lambda x:float(x or 0)
star=[s for s in S if s in G and f(G[s]['rvs_spec_sig_to_noise'])>200]
ctl=sorted((s for s in G if s not in S and f(G[s]['rvs_spec_sig_to_noise'])>330 and .75<f(G[s]['bp_rp'])<1.45 and .02<f(C[s]['light'])<.13 and f(N[s]['semi_amplitude_primary'])>5),key=lambda s:-f(G[s]['rvs_spec_sig_to_noise']))[:18]
if not os.path.exists('tmp.csv'): tap("SELECT source_id,phot_g_mean_mag,bp_rp,parallax,rvs_spec_sig_to_noise,rv_nb_transits FROM gaiadr4.gaia_source WHERE parallax>110 AND bp_rp BETWEEN 1.5 AND 3.2 AND rvs_spec_sig_to_noise>250 AND ruwe<1.4",'tmp.csv')
T=sorted(csv.DictReader(open('tmp.csv')),key=lambda r:f(r['bp_rp']))
tem=[min(T,key=lambda r:abs(f(r['bp_rp'])-c))['source_id'] for c in(1.6,1.85,2.1,2.3,2.5,2.7,2.9)]
def go(a):
    k,s=a; o=f'ep/{k}.{s}'
    if os.path.exists(o): return 0
    for _ in range(4):
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(FORMAT='csv',RELEASE='Gaia DR4',DATA_STRUCTURE='DATAMODEL_STANDARD',RETRIEVAL_TYPE=k,ID='Gaia DR4 '+s),timeout=100)
            if r.ok and len(r.content)>500: open(o,'wb').write(r.content); return 0
            e=str(r.status_code)+r.text[:60]
        except Exception as x: e=repr(x)[:60]
        time.sleep(4)
    print(a,e,flush=True); return 1
if __name__=='__main__':
    print('stars',len(star),'controls',[(s,C[s]['light'],C[s]['m2'],N[s]['semi_amplitude_primary'][:5],G[s]['rvs_spec_sig_to_noise'][:5]) for s in ctl]); print('templates',[(t,[r['bp_rp'][:4] for r in T if r['source_id']==t]) for t in tem],flush=True)
    with ThreadPoolExecutor(4) as p: print('failed',sum(p.map(go,[(k,s) for s in star+ctl+list(dict.fromkeys(tem)) for k in('EPOCH_SPECTRUM_RVS','EPOCH_PARAMETERS_RVS_SINGLE')])))

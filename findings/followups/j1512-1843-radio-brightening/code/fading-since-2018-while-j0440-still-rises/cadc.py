# lists every VLASS quick look image at the sky positions, from the Canadian archive (CADC)
import requests,csv,io,json
from concurrent.futures import ThreadPoolExecutor
P={'J0142':(25.664484,-37.393471),'J0440':(70.105342,23.237233),'J0753':(118.362917,45.690611),'J1059':(164.909542,-8.927333),'J1512':(228.147839,-18.731738),'J0849':(132.460221,47.931150)}
def go(k):
    q="SELECT obs_publisher_did,t_min,t_max FROM ivoa.ObsCore WHERE obs_collection='VLASS' AND CONTAINS(POINT('ICRS',%f,%f),s_region)=1"%P[k]
    for _ in range(3):
        try: return k,list(csv.DictReader(io.StringIO(requests.get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync',params=dict(LANG='ADQL',FORMAT='csv',QUERY=q),timeout=35).text)))
        except Exception as e: x=e
    return k,[]
if __name__=='__main__':
    with ThreadPoolExecutor(6) as p: R=dict(p.map(go,P))
    json.dump(R,open('cadc.json','w'))
    for k,L in R.items(): print(k,len(L)); [print('  ',l['obs_publisher_did'].split('/')[-1],l['t_min'][:9]) for l in sorted(L,key=lambda l:l['t_min'])]

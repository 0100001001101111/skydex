"""Object lists of the two plates from the SDSS database"""
import requests
q="select s.plate,s.mjd,s.fiberid,s.class,s.subclass,s.snMedian,s.ra,s.dec,s.run2d,s.z from SpecObjAll s where s.plate=%d and s.mjd=%d and %s"
for p,m,f in((3949,55650,500),(2161,53878,320)):
    for o,c in(('st',"s.class='STAR' and s.snMedian>8"),('all',f's.fiberid<={f} and s.snMedian>6')):
        t=requests.get('https://skyserver.sdss.org/dr17/SkyServerWS/SearchTools/SqlSearch',params=dict(cmd=q%(p,m,c),format='csv')).text
        open(f'{o}_{p}.csv','w').write('\n'.join(l for l in t.splitlines() if not l.startswith('#'))+'\n')

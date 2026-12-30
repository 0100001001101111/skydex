# dates of the RACS fields, and every RACS image on the sources
import csv,io
from casda import q; from concurrent.futures import ThreadPoolExecutor
F=['RACS_0131-37','RACS_0431+25','RACS_0754+43','RACS_1057-06','RACS_1516-18','RACS_0144-37','RACS_0434+23','RACS_0744+46','RACS_1106-09','RACS_1511-18']
def g(f): return f,q(f"select obs_id,filename,t_min,em_min,quality_level from ivoa.obscore where filename like 'image.i.{f}.%taylor.0.restored.conv.fits'")
with ThreadPoolExecutor(5) as p:
    for f,s in p.map(g,F):
        print(f)
        for r in sorted(csv.DictReader(io.StringIO(s)),key=lambda r:r.get('t_min') or ''): print('   ',r.get('obs_id'),r.get('filename'),r.get('t_min'),'%.0f MHz'%(299.79/float(r['em_min'])) if r.get('em_min') else s[:200],r.get('quality_level'))

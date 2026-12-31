"""ASAS-SN V3 light curves by Gaia id, one after the other (limit 30 per minute)"""
import csv,time,requests,os
for r in csv.DictReader(open('ent/rg_catalog.csv')):
    o='as/%s.csv'%r['no']
    if os.path.exists(o): continue
    t=time.time(); q=requests.get('https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20'+r['gaia_dr4']+'/lc?format=csv',timeout=90); print(r['no'],r['name'],q.status_code,len(q.text),q.text[:80].replace('\n','|') if q.status_code!=200 else '',flush=True)
    if q.status_code==200: open(o,'w').write(q.text)
    time.sleep(max(0,2.5-(time.time()-t)))

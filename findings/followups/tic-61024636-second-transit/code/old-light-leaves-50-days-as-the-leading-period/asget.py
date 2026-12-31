"""ASAS-SN V3 light curves of the star and of comparison stars like it, one after the other (limit 30 per minute)"""
import csv,time,requests,os
L=['6712580025863902720']+[r['source_id'] for r in csv.DictReader(open('d/cmp.csv')) if r['source_id']!='6712580025863902720'][:24]
for s in L:
    o='as/%s.csv'%s
    if os.path.exists(o): continue
    t=time.time(); q=requests.get('https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR3%20'+s+'/lc?format=csv',timeout=90); print(s,q.status_code,len(q.text),flush=True)
    if q.status_code==200: open(o,'w').write(q.text)
    time.sleep(max(0,2.5-(time.time()-t)))

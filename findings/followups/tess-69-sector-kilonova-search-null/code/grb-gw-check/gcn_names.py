import json,glob,re,csv,sys
from astropy.time import Time
DR={"J0312-1030","J1153+4327","J2103-3926"};ev=[(r["name"],float(r["peak_btjd"])+56999.5,10 if r["shape"]=="slower" else 5,r["ra_deg"],r["dec_deg"]) for r in csv.DictReader(open(sys.argv[1])) if r["name"] not in DR]
N={}
for f in glob.glob("/tmp/dl/gcn/x/archive.json/*.json"):
    j=json.load(open(f))
    for m in set(re.findall(r"\b(GRB|EP|sb|SVOM|IXT|MAXI|XRF|FXT)[ -]?(\d{6}[A-Za-z]?)\b",(j.get("eventId") or "")+" "+j.get("subject",""))): N.setdefault(m[0]+m[1],[]).append((j["circularId"],j["subject"]))
import pickle;out={}
for e,t,p,ra,de in ev:
    L=[]
    for n,c in N.items():
        d=re.search(r"\d{6}",n)[0]
        try:x=Time(f"20{d[:2]}-{d[2:4]}-{d[4:]}").mjd
        except Exception:continue
        if x+1>=t-p and x<=t+.5: L.append((n,len(c),c[0]))
    out[e]=sorted(L);print(e,ra,de,len(L),[l[0] for l in sorted(L)])
json.dump(out,open("/tmp/work/gcn_names.json","w"))

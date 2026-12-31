import requests,json,time
S=requests.Session();out=[];u="https://gracedb.ligo.org/api/superevents/";s=0
q="category: Production"
while 1:
    r=S.get(u,params=dict(query=q,count=100,start=s,format="json"),timeout=60)
    if r.status_code!=200: print(r.status_code,r.text[:200]);break
    j=r.json();out+=j["superevents"];s+=100
    if s>=j["numRows"]:break
json.dump(out,open("/tmp/dl/gw/superevents.json","w"));print(len(out))
from collections import Counter
print(Counter("SIGNIF_LOCKED" in e["labels"] for e in out),Counter("ADVNO" in e["labels"] for e in out),out[-1]["superevent_id"],out[0]["superevent_id"])

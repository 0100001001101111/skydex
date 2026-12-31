import re,csv
from astropy.coordinates import SkyCoord
from astropy.time import Time
t=open("/tmp/dl/swift/table.txt",errors="replace").read();O=[]
for r in re.findall(r"<tr.*?</tr>",t,re.S):
    c=[re.sub(r"<[^>]+>","|",x).replace("&nbsp;","").strip("| \n") for x in re.findall(r"<td.*?</td>",r,re.S)]
    if len(c)<11 or not re.match(r"\d{6}",c[0]):continue
    n=c[0].strip("|"); 
    m=re.match(r"(\d\d:\d\d:\d\d)",c[1]); mjd=Time(f"20{n[:2]}-{n[2:4]}-{n[4:6]}T{m[1] if m else '12:00:00'}").mjd
    try: t90=float(re.sub("[~<>]","",c[6]))
    except: t90=""
    ra=dec=err=None
    try:
        k=SkyCoord(c[7],c[8],unit=("hourangle","deg"));ra,dec=k.ra.deg,k.dec.deg
        e=re.findall(r"[\d.]+",c[9]);err=float(e[0])/3600 if e else 10/3600
    except Exception:
        try: ra=float(c[3].split("|")[0]);dec=float(c[4].split("|")[0]);e=re.findall(r"[\d.]+",c[5]);err=float(e[0])/60 if e else 4/60
        except Exception:pass
    O.append([n,mjd,t90,ra,dec,err])
csv.writer(open("/tmp/dl/swift/swift.csv","w")).writerows(O);print(len(O),sum(o[3] is None for o in O),O[0])

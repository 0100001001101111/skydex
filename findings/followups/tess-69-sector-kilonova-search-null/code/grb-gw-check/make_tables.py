import sys,os,csv,json,numpy as np;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P);import match as M
if __name__=="__main__":
    ev=[dict(name=r["name"],ra=float(r["ra_deg"]),dec=float(r["dec_deg"]),t=float(r["peak_btjd"])+56999.5,pre=10. if r["shape"]=="slower" else 5.) for r in csv.DictReader(open(sys.argv[1])) if r["name"] not in M.DROP]
    G,S,W=M.load(ev);S=[s for s in S if "in" in s]
    print("GBM",min(g["mjd"] for g in G),max(g["mjd"] for g in G),"Swift bis",max(s["mjd"] for s in S),"GBM pro Jahr",np.histogram([g["mjd"] for g in G],bins=[57966+365*i for i in range(11)])[0])
    kinds=[("gbm_short",[g for g in G if g["short"] and not g["local"]]),("gbm_localised",[g for g in G if g["local"]]),("gbm_long",[g for g in G if not g["short"] and not g["local"]]),("swift",S),("gw_neutron_star",[w for w in W if w["ns"]]),("gw_other",[w for w in W if not w["ns"]])]
    a=csv.writer(open(P+"/in_window.csv","w"),lineterminator="\n");b=csv.writer(open(P+"/position_matches.csv","w"),lineterminator="\n")
    a.writerow("event,list,trigger,mjd,days_from_peak,t90_s,area90_deg2,credible_level_or_separation_deg,inside_90pct".split(","));b.writerow("event,list,trigger,mjd".split(","))
    for j,e in enumerate(ev):
        lo,hi=M.win(e)
        for k,L in kinds:
            for x in sorted(L,key=lambda x:x["mjd"]):
                n=x.get("name",x.get("id"))
                if lo<=x["mjd"]<=hi:a.writerow([e["name"],k,n,"%.5f"%x["mjd"],"%.3f"%(x["mjd"]-e["t"]),x.get("t90") if x.get("t90")==x.get("t90") else "","%.1f"%x["area"] if x.get("area") else "","%.4f"%x["lvl"][j],"yes" if x["in"][j] else "no"])
                if x["in"][j]:b.writerow([e["name"],k,n,"%.5f"%x["mjd"]])

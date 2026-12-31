"""Run python check.py from any directory with Python 3.10 or later.

Recompute radial RMS, D101 generalized chi-square and satellite separations
from the attached tables. The orbit integrations are separate.
"""
import csv
import math
from pathlib import Path

def read(name):
    with (Path(__file__).parent/name).open(encoding="utf-8",newline="") as f:
        return list(csv.DictReader(f))

def angle(r):
    a,b,c,d=[math.radians(float(r[k])) for k in
             ('observed_ra_deg','observed_dec_deg','predicted_ra_deg','predicted_dec_deg')]
    s=math.sin((b-d)/2)**2+math.cos(b)*math.cos(d)*math.sin((a-c)/2)**2
    return math.degrees(2*math.asin(math.sqrt(s)))*3600

def chi2(rows):
    idx={(r["row_id"],q):2*i+j for i,r in enumerate(rows) for j,q in enumerate("EN")}
    v=[float(r[k]) for r in rows for k in ("oc_east_as","oc_north_as")]
    n=len(v)
    m=[[0.0]*n for _ in range(n)]
    for r in read("d101_covariance.csv"):
        i=idx[r["row1"],r["axis1"]]
        j=idx[r["row2"],r["axis2"]]
        m[i][j]=m[j][i]=float(r["covariance_arcsec2"])
    # Eliminate the covariance matrix in place. Whiten the residuals in the same order.
    out=0.
    for i in range(n):
        assert m[i][i]>0
        out+=v[i]*v[i]/m[i][i]
        for j in range(i+1,n):
            f=m[j][i]/m[i][i]
            v[j]-=f*v[i]
            for k in range(i+1,n):
                m[j][k]-=f*m[i][k]
    return out

obs=read("astrometry.csv")
screen=read("satellites.csv")
cat=read("catalog.csv")
assert len(cat)==4 and len(obs)==44 and len(screen)==1160
for item in cat:
    name=item["tracklet"]
    rows=[r for r in obs if r["tracklet"]==name and r["fit"]=="1"]
    assert len(rows)==10 and sum(float(r["mjd_utc"])<60000 for r in rows)==6
    radii=[math.hypot(float(r["oc_east_as"]),float(r["oc_north_as"]))for r in rows]
    rms=math.sqrt(sum(v*v for v in radii)/len(rows))
    assert abs(rms-float(item["rms_as"]))<1.e-7
    dist=[]
    for r in rows:
        test=[t for t in screen if t["candidate"]==name and abs(float(r["mjd_utc"])-float(t["mjd_utc"]))<2e-8]
        assert len(test)==len(set(t["naif_id"] for t in test))==29
        for t in test:
            assert abs(float(t["observed_ra_deg"])-float(r["ra_deg"]))<1.e-7
            assert abs(float(t["observed_dec_deg"])-float(r["dec_deg"]))<1.e-7
            value=angle(t)
            assert abs(value-float(t["separation_arcsec"]))<0.0001
            dist.append(value)
    print(name,"radial RMS %.6f arcsec, nearest moon %.3f arcsec"%(rms,min(dist)))
    if name=="u24108b":
        s=chi2(rows)
        assert abs(s-6.92188237)<1.e-6
        print("D101 chi-square %.6f (14 dof)"%s)
    else:
        for r in [x for x in obs if x["tracklet"]==name and x["fit"]=="0"]:
            print("  withheld",r["station"],r["mjd_utc"],"%.3f arcsec"%math.hypot(float(r["oc_east_as"]),float(r["oc_north_as"])))
variants=read("comparison.csv")
print("D101 smaller linkage penalty in %d/%d variants"%(sum(float(r["D101_added_chi2"])<float(r["D31_added_chi2"]) for r in variants),len(variants)))

# Additional predictions and season tests. Offsets in the new residual tables
# are computed minus measured. The original scatter plot uses the opposite sign.
def separation(row, observed, predicted):
    return angle(dict(observed_ra_deg=row[observed+"_ra_deg"],
                      observed_dec_deg=row[observed+"_dec_deg"],
                      predicted_ra_deg=row[predicted+"_ra_deg"],
                      predicted_dec_deg=row[predicted+"_dec_deg"]))

frames=read("hsc_frames.csv")
assert len({r["frame"] for r in frames})==len(frames)==48
for r in read("hsc_transfer.csv"):
    assert sum(s["night"]==r["night"] for s in frames)==int(r["shutters"])
    raw=separation(r,"raw","early")
    alt=separation(r,"raw","without_2004")
    adj=separation(r,"adjusted","early")
    for v,key in [(raw,"raw_miss_as"),(alt,"raw_without_2004_as"),(adj,"adjusted_miss_as")]:
        assert abs(v-float(r[key]))<0.0001
    print("u24112b",r["night"],"early-only prediction %.3f arcsec, without 2004 %.3f arcsec"%(raw,alt))

centres=read("omitted_positions.csv")
seasons=read("season_fits.csv")
assert len(seasons)==13 and len(centres)==40
for s in seasons:
    omitted=s["omitted"]
    train=s["fit_years"].split("+")
    assert omitted[:4] not in train
    if omitted.startswith("2024"):
        assert "2025" not in train
    group=[r for r in centres if (r["tracklet"],r["omitted"])==(s["tracklet"],omitted)]
    assert len(group)==int(s["centres"])
    errors=[]
    for r in group:
        assert r["date_or_utc"][:4] not in train
        err=math.hypot(float(r["computed_minus_measured_e_as"]),float(r["computed_minus_measured_n_as"]))
        assert abs(err-float(r["radial_as"]))<1.e-8
        errors.append(err)
    rms=math.sqrt(sum(v*v for v in errors)/len(errors))
    assert abs(rms-float(s["rms_as"]))<1.e-7
    assert abs(max(errors)-float(s["worst_as"]))<1.e-7
    print(s["tracklet"],"omitted",omitted,"RMS %.3f arcsec"%rms)

grids=read("early_grids.csv")
signals=read("early_images.csv")
assert len(grids)==372 and len(signals)==12
for r in signals:
    patch=[v for v in grids if (v["tracklet"],v["night"])==(r["tracklet"],r["night"])]
    assert len(patch)==31 and len({v["north_as"] for v in patch})==31
    centre=next(v["east_+0.0_as"] for v in patch if float(v["north_as"])==0)
    assert bool(centre)==bool(r["fixed"])
    if centre:
        assert abs(float(centre)-float(r["fixed"]))<0.00001

models=read("models.csv")
blocks=read("model_residuals.csv")
assert len({m["test"] for m in models})==len(models)==15
for m in models:
    cost=sum(float(b["block_chi2"]) for b in blocks if b["test"]==m["test"])
    assert abs(cost-float(m["chi2"]))<0.00002
    print(m["tracklet"],m["source_2008"],m["model"],"%.3f d, chi2 %.3f for %s dof"%(float(m["period_days"]),cost,m["dof"]))

d102=read("d102_predictions.csv")
for test in dict.fromkeys(r["test"] for r in d102):
    a=[r for r in d102 if r["test"]==test]
    assert len(a)==4 and {r["utc_minute"][:4] for r in a}=={"2004","2007"}
    rms=math.sqrt(sum(float(r["computed_minus_measured_e_as"])**2+
                      float(r["computed_minus_measured_n_as"])**2 for r in a)/len(a))
    print(test,"earlier positions RMS %.3f arcsec"%rms)

# Recreate the signed controls on the six archived paths. The coefficients
# are positive, so taking absolute values considers all four sign pairs.
trials=read("native_models.csv")
controls=read("native_controls.csv")
assert len(trials)==6 and len(controls)==200
def combine(a,b,t):
    x,y=float(t["weight21"]),float(t["weight24"])
    assert min(x,y)>0
    return (x*a+y*b)/math.hypot(x,y)
def available(year):
    return {r["offset_id"]:[abs(float(r[t["model"]+"_"+year])) for t in trials]
            for r in controls if all(r[t["model"]+"_"+year] for t in trials)}
sep,nov=available("21"),available("24")
assert (len(sep),len(nov))==(200,174)
for t in trials:
    value=combine(float(t["z21"]),float(t["z24"]),t)
    assert abs(value-float(t["combined"]))<1.e-8
    if t["model"]=="12plus07_omit24":
        for year,r in zip(["21","24"],read("hsc_transfer.csv")):
            assert abs(float(t["z"+year])-float(r["fixed"]))<1.e-5

pairs=[]
for i,a in sep.items():
    for j,b in nov.items():
        score=max(combine(x,y,t) for x,y,t in zip(a,b,trials))
        pairs.append((i,j,score,a,b))
for t in trials:
    for mode in ("cartesian","equal"):
        subset=pairs if mode=="cartesian" else [p for p in pairs if p[0]==p[1]]
        joint=[p for p in subset if p[2]>=float(t["combined"])]
        both=sum(any(x>=float(t["z21"]) and y>=float(t["z24"]) for x,y in zip(a,b))
                 for _,_,_,a,b in subset)
        assert [len(subset),len(joint),both]==[int(t[mode+"_"+k]) for k in ("controls","joint_ge","both_ge")]
        print(t["model"],mode,"joint %d/%d, both %d, distinct offsets in joint matches %d and %d" %
              (len(joint),len(subset),both,len({p[0] for p in joint}),len({p[1] for p in joint})))

# Recompute chi-square, ranks and the agreement of the two halves.
for r in read("identity.csv"):
    assert int(r["dof"]) == 14 and r["converged"] == "True"
    assert abs(float(r["chi2"]) - float(r["old"]) - float(r["modern"])) < 1e-6
    assert abs(sum(float(r["w"+str(i)])**2 for i in range(1,9)) - float(r["modern"])) < 1e-6
for r in read("endpoints.csv"):
    assert abs(sum(float(r[k]) for k in ("early","last","modern")) - float(r["chi2"])) < 1e-6
for r in read("shared_light.csv"):
    assert abs(float(r["gain_from_B"]) - (float(r["peak"])**2 - float(r["b"])**2)) < 1e-5
for r in read("saved_vectors.csv"):
    d = [float(q["observed_minus_computed_radial_as"]) for q in read("saved_forecasts.csv")
         if q["path"] == r["path"] and q["day"].startswith("Dec")]
    assert len(d) == 4
    assert abs(math.sqrt(sum(v*v for v in d)/4) - float(r["December_RMS_as"])) < 1e-7
controls = read("november_controls.csv")
models = read("november_models.csv")
for r in models:
    scores = [float(q[r["test"]]) for q in controls if q["reference"] == r["reference"] and q[r["test"]]]
    assert scores[0] == float(r["fixed"]) and len(scores)-1 == int(r["controls"])
    assert sum(x >= scores[0] for x in scores[1:]) == int(r["ge"])
for ref, main, expected in [("D101_01","D101_profiles_664",(0,0,89)),
                             ("D102_02","D102_endpoints_948",(8,15,148))]:
    keys = (["D101_profiles_664","D31_profiles_948"] if ref == "D101_01" else
            [r["test"] for r in models if r["test"].startswith("D102_endpoints_")])
    data = [[float(q[k]) for k in keys] for q in controls if q["reference"] == ref and all(q[k] for k in keys)]
    counts = []
    for sign in (False,True):
        values = [max(map(abs,row)) if sign else max(row) for row in data]
        counts.append(sum(v >= values[0] for v in values[1:]))
    assert (*counts,len(data)-1) == expected
    peaks = {r["subset"]:r for r in read("november_peaks.csv") if r["test"] == main}
    dist = math.hypot(*(float(peaks["first"][k])-float(peaks["last"][k]) for k in ("peak_east_as","peak_north_as")))
    frames = [r for r in read("november_frames.csv") if r["test"] == main]
    assert len(set(r["exposure"] for r in frames)) == 36
    assert sum(r["group"]=="NovB" for r in frames) == 12
    assert min(float(r["drop_one_fixed_background"]) for r in frames) == float(peaks["all"]["min_omit"])
    field = [r for r in read("november_grids.csv") if r["test"] == main]
    assert len(field) == 625
    for label,p in peaks.items():
        assert abs(float(field[312][label])-float(p["score"])) < 1e-4
    print(main,"half separation %.3f arcsec" % dist,"joint control counts",expected)
    group = [r for r in read("november_transfers.csv") if r["path"] == ref and
             r["combined"] and r["main_valid"] == r["interleaved_valid"] == "45"]
    for k in ("main_in_other","interleaved_in_other"):
        count = sum(float(r[k]) >= float(group[0][k]) for r in group[1:])
        assert (count,len(group)-1) == ((0,79) if ref=="D101_01" else (4,148))

# D102. Replay the August 3 time assignments, the fixed-location score
# and the six-period comparison using only archived measurements.
from itertools import permutations
from statistics import median
aug=read("d102_august_matrix.csv")
assert len(aug)==7 and len({r["sensor"] for r in aug})==7
w=[float(r["weight"]) for r in aug]
m=[[float(r["p%d"%j]) for j in range(7)] for r in aug]
def clamp(v):
    return max(-3.5,min(3.5,v))
def assignment(order):
    return sum(w[i]*clamp(m[i][j]) for i,j in enumerate(order))
actual=assignment(range(7))
assert all(m[i][i]>0 for i in range(7))
nt=sum(assignment(p)>=actual for p in permutations(range(7)))
assert nt==9
rays=read("d102_august_offsets.csv")
assert len(rays)==3073 and int(rays[0]["offset"])==0
points=[[float(r["f%d"%i]) for i in range(7)] for r in rays]
assert all(abs(points[0][i]-m[i][i])<1e-6 for i in range(7))
def response(v,ix):
    use=[i for i in ix if math.isfinite(v[i])]
    den=math.sqrt(sum(w[i]**2 for i in use))
    if den<0.78*math.sqrt(sum(w[i]**2 for i in ix)):
        return math.nan
    return sum(w[i]*clamp(v[i]) for i in use)/den
def replay(ix):
    values=[response(p,ix) for p in points]
    valid=[v for v in values[1:] if math.isfinite(v)]
    center=median(valid)
    sd=1.4826*median(abs(v-center) for v in valid)
    return (values[0]-center)/sd,sum(v>=values[0] for v in valid),len(valid)
idx=list(range(7))
groups=dict(all=idx,first=idx[:3],last=idx[3:],odd=idx[::2],even=idx[1::2])
for chip in ("7","9"):
    groups["CCD"+chip]=[j for j,r in enumerate(aug) if r["sensor"].endswith("_"+chip)]
for j in idx:
    groups["drop"+str(j)]=[k for k in idx if k!=j]
for r in read("d102_august_subsets.csv"):
    z,g,n=replay(groups[r["subset"]])
    assert abs(z-float(r["score"]))<0.0001
    assert (g,n)==(int(r["ge"]),int(r["controls"]))
print("D102 August 3",replay(idx),"assignment count",nt,"of 5040")
def comparison(file,ref):
    rr=[r for r in read(file) if not ref or r["reference"]==ref]
    keys=sorted(k for k in rr[0] if k.startswith("D102_endpoints_"))
    assert len(keys)==6 and int(rr[0]["offset"])==0
    data=[tuple(float(r[k]) for k in keys) for r in rr]
    assert keys[data[0].index(max(data[0]))]=="D102_endpoints_948"
    valid=[v for v in data[1:] if all(map(math.isfinite,v))]
    return keys,data[0],valid
ka,fa,va=comparison("d102_august_controls.csv",None)
kb,fb,vb=comparison("november_controls.csv","D102_02")
assert ka==kb and (len(va),len(vb))==(2458,148)
assert (sum(max(x)>=max(fa) for x in va),sum(max(x)>=max(fb) for x in vb))==(239,8)
assert abs(max(fa)-replay(idx)[0])<0.0001
both=combined=0
for a in va:
    for b in vb:
        both+=any(x>=max(fa) and y>=max(fb) for x,y in zip(a,b))
        combined+=max(x+y for x,y in zip(a,b))>=max(fa)+max(fb)
assert (both,combined)==(311,1409)
print("D102 paired controls",both,combined,"of",len(va)*len(vb))
series=read("d102_timeline.csv")
assert len({r["UTC"] for r in series})==46
assert sum(r["UTC"].startswith("2002") for r in series)==10
selection=read("d102_trials.csv")
assert len(selection)==41
choice=max(selection,key=lambda r:float(r["sep15"])+float(r["sep16"]))
assert abs(float(choice["period"])-947.3501823)<1e-5
print("D102 September 2004 choice",choice["period"],"days")

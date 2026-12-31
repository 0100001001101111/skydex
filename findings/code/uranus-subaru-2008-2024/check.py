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

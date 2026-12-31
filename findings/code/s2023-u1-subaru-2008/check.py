"""Recalculate precovery diagnostics from archived inputs with the Python standard library."""
import csv
import json
from math import hypot, sqrt
from pathlib import Path
from collections import Counter

root=Path(__file__).resolve().parent
def read(n):
    return json.loads((root/n).read_text(encoding="utf-8"))

def mahalanobis(residual,covariance):
    v=list(residual)
    a=[row[:] for row in covariance]
    total=0.
    for i in range(len(v)):
        assert a[i][i]>0
        total+=v[i]**2/a[i][i]
        for j in range(i+1,len(v)):
            f=a[j][i]/a[i][i]
            v[j]-=f*v[i]
            for k in range(i+1,len(v)):
                a[j][k]-=f*a[i][k]
    return total

with (root/"frames.csv").open(encoding="utf-8",newline="") as f:
    frames=list(csv.DictReader(f))
assert len(frames)==len({r["exposure"] for r in frames})==196
assert Counter(int(r["night_mjd"]) for r in frames)=={54710:69,54711:68,54738:59}
data=read("orbit.json")
obs=data["observations"]
assert len(obs)==20 and all(o['kind']=='native_nightly' for o in obs[:3])
r=data["residuals_en_arcsec"]
t=[o["mjd"]for o in obs]
rad=[hypot(x,y) for x,y in r]
def rms(val):
    return sqrt(sum(x*x for x in val)/len(val))
cov=data["full_observation_covariance_EN_arcsec2"]
stat=mahalanobis([x for pair in r for x in pair],cov)
assert abs(stat-29.868954033)<1e-6
print("Subaru images by date",dict(Counter(row["night_mjd"] for row in frames)))
print("Arc in days, reference and extended",round(max(t)-min(t[3:]),3),round(max(t)-min(t),3))
print("3 archival, 17 reference and 20 combined radial RMS (arcsec)",*[round(x,6) for x in (rms(rad[:3]),rms(rad[3:]),rms(rad))])
print("Full covariance chi-square %.6f for %d dof"%(stat,2*len(obs)-6))
test=read("september2.json")
sep=hypot(*test["residual_prediction_minus_observation_EN_arcsec"][0])
chi=mahalanobis(test["conditional_innovation_EN_arcsec"],test["conditional_predictive_covariance_EN_arcsec2"])
assert abs(chi-1.635821267)<1e-6
print("September 2 withheld offset %.5f arcsec, conditional chi-square %.6f"%(sep,chi))
fo=read("findorb.json")
assert fo["used"]==fo["count"]==20 and not fo["excluded"]
print("Seeded Find_Orb replay (row errors only)",fo["used"],"used, chi-square",round(fo["chi2"],6))


# The 1999 test is separate from the fit above. The first row of cf_offsets is
# always the predicted track. All other rows use the same four times.
from itertools import permutations


def audit_rows(name):
    with (root / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def verify_1999():
    with (root / "cf_times.csv").open() as f:
        frames = csv.reader(f)
        ids = next(frames)
        a = [[float(n) for n in row] for row in frames]
    assert ids == [r["obs"] for r in audit_rows("cf_frames.csv")]
    assert len(a) == len(ids) == 4
    actual = sum(row[i] for i, row in enumerate(a))
    times = [sum(a[i][j] for i, j in enumerate(order)) for order in permutations(range(4))]
    assert sum(s >= actual for s in times) == 1
    assert all(row[i] == max(row) for i, row in enumerate(a))
    local = audit_rows("cf_offsets.csv")
    assert float(local[0]["east"]) == float(local[0]["north"]) == 0
    score = float(local[0]["score"])
    above = [r for r in local[1:] if float(r["score"]) >= score]
    assert (len(local)-1, len(above), sum(int(r["correct"]) for r in above)) == (291, 6, 2)
    field = {r["tile"]: r for r in audit_rows("cf_field.csv")}
    trinculo = float(field.pop("Trinculo")["centre"])
    assert abs(float(field.pop("U1")["centre"]) - score) < 1e-5
    counts = [sum(int(r[k]) for r in field.values()) for k in ("valid", "high", "high_correct")]
    assert len(field) == 118 and counts == [31476, 655, 87]
    models = audit_rows("cf_scores.csv")
    drops = [float(r["score"]) for r in models if len(r["frames"]) == 3]
    assert len(drops) == 4 and min(drops) > 1.50
    assert abs(float(models[0]["score"]) - score) < 1e-5
    assert round(trinculo, 2) == 5.37
    coverage = audit_rows("cf_coverage.csv")
    assert len(coverage) == 78 and [r["obs"] for r in coverage if float(r["edge"]) > 0] == ids
    prospects = audit_rows("prospero_fields.csv")
    assert len(prospects) == 14
    assert sum(r["utc_obs"].startswith("1999-09") for r in prospects) == 6
    print("CFHT July 18, 1999, at the archived orbit: %+.2f, reverse %+.2f, Trinculo %+.2f"
          % (score, float(local[0]["reversed"]), trinculo))
    print("Correct exposure order ranked first of 24. Field comparisons meeting both tests:",
          counts[2], "of", counts[0])
    print("The 1999 forecast contributes no astrometry to the 20-position orbit.")


verify_1999()

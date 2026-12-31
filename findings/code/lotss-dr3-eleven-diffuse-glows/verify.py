#!/usr/bin/env python3
"""Recompute the numbers quoted in the entry from catalog.csv and observations.csv (standard library only)."""
import csv
import math
from pathlib import Path

HERE = Path(__file__).parent
cat = list(csv.DictReader(open(HERE / "catalog.csv")))
obs = list(csv.DictReader(open(HERE / "observations.csv")))


def kpc_per_arcmin(z, n=5000):
    d = sum(1 / math.sqrt(.3 * (1 + (i + .5) * z / n) ** 3 + .7) for i in range(n)) * z / n * 299792.458 / 70
    return d / (1 + z) * 1000 * math.pi / 10800


print(len(cat), "glows,", len(obs), "separate observations")
print("faintest single detection:", min(float(o["sigma"]) for o in obs), "sigma; random circles reaching a glow:", max(float(o["share_of_random_circles"]) for o in obs), "at most")
for r in cat:
    o = [x for x in obs if x["name"] == r["name"]]
    assert len(o) == int(r["lofar_observations"]) >= 2
    f = [float(x["flux_mJy"]) for x in o]
    size = f"{float(r['size_arcmin']) * kpc_per_arcmin(float(r['redshift'])):.0f} kpc ({r['redshift_how']})" if r["redshift"] else "no distance"
    print(f"{r['name']}: {r['size_arcmin']} arcmin, {size}; {r['flux_144_mJy']} +/- {r['flux_err_mJy']} mJy; single observations {min(f)} to {max(f)} mJy")
print("also seen by another survey:", [r["name"].split()[1] for r in cat if r["also_seen_by"]])
print("measured redshift:", sum(r["redshift_how"] == "measured" for r in cat), "estimated:", sum(r["redshift_how"].startswith("est") for r in cat), "none:", sum(r["redshift_how"] == "none" for r in cat))

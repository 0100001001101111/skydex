#!/usr/bin/env python3
"""Recompute every number quoted in the entry from the attached tables (standard library only)."""
import csv
import math
from pathlib import Path

HERE = Path(__file__).parent
obs = list(csv.DictReader(open(HERE / "observations.csv")))
flux = {r["survey"]: r for r in csv.DictReader(open(HERE / "flux.csv"))}
H0, OM = 70.0, 0.3
Z = 0.07308


def kpc_per_arcsec(z, n=20000):
    dz = z / n
    d = sum(1 / math.sqrt(OM * (1 + (i + .5) * dz) ** 3 + 1 - OM) for i in range(n)) * dz * 299792.458 / H0
    return d / (1 + z) * 1000 * math.pi / 648000


def sep(a, d, b, e):
    a, d, b, e = map(math.radians, (a, d, b, e))
    return math.degrees(math.acos(math.sin(d) * math.sin(e) + math.cos(d) * math.cos(e) * math.cos(a - b))) * 60


s = kpc_per_arcsec(Z)
print(f"scale {s:.3f} kpc per arcsec at z = {Z}")
print(f"ring: {2 * 102 / 60:.1f} by {2 * 102 * .7 / 60:.1f} arcmin, {2 * 102 * s:.0f} by {2 * 102 * .7 * s:.0f} kpc")
print(f"host to ring centre: {sep(229.1528, 48.6873, 229.2550, 48.7167):.1f} arcmin, {sep(229.1528, 48.6873, 229.2550, 48.7167) * 60 * s:.0f} kpc")
print(f"catalogued length: 22.4 arcmin, {22.4 * 60 * s / 1000:.2f} Mpc")
for r in obs:
    print(f"{r['date']} {r['pointing']}: rim - centre {r['rim_minus_centre']} +/- {r['scatter']} uJy/beam = {float(r['rim_minus_centre']) / float(r['scatter']):.1f} sigma; {r['copies_reaching']} of {r['copies']} copies reach it")
a, b = flux["LoTSS DR3"], flux["LoLSS DR1"]
print(f"144 MHz {a['flux_mJy']} +/- {a['err_mJy']} mJy, 54 MHz {b['flux_mJy']} +/- {b['err_mJy']} mJy: spectral index {math.log(float(b['flux_mJy']) / float(a['flux_mJy'])) / math.log(54 / 144):.1f}")
n = flux["NVSS"]
print(f"NVSS {n['flux_mJy']} +/- {n['err_mJy']} mJy: 2 sigma upper limit {float(n['flux_mJy']) + 2 * float(n['err_mJy']):.0f} mJy, index below {math.log((float(n['flux_mJy']) + 2 * float(n['err_mJy'])) / float(a['flux_mJy'])) / math.log(1400 / 144):.1f}")

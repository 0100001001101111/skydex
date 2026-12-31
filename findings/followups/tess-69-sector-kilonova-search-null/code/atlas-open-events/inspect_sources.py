"""Collects what is needed to judge the sources found in the offset fields of the controls.  Loads nothing, changes no other file.
Run:  python3 inspect_sources.py        Writes inspect_sources.zip next to this script.  Needs area_verdicts.csv from search_images.py."""
import csv, io, math, os, sys, warnings, zipfile
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import evaluate as ev, query_ztf_images as qi, search_images as si
warnings.filterwarnings("ignore")
HALF, OUT = 25, os.path.join(si.H, "inspect_sources.zip")

def stamps(name, ra, dec):
    """Light curve at one place and a small image (NaN: no data) of every exposure, also of those of bad quality."""
    folder = os.path.join(qi.OUT, name); L = []; S = []
    with open(os.path.join(folder, "index.csv"), encoding="utf-8") as f: rows = [r for r in csv.DictReader(f) if r["state"] == "ok"]
    for r in rows:
        with fits.open(os.path.join(folder, r["file"] + "_diff.fits")) as h: d, hd = np.array(h[0].data, float), h[0].header.copy()
        with fits.open(os.path.join(folder, r["file"] + "_psf.fits")) as h: psf = np.array(h[0].data, float)
        d = si.without_fill(d, hd); c = 10 ** (-0.4 * (float(hd["MAGZP"]) - ev.ZP)); x, y = (float(v) for v in WCS(hd).all_world2pix(ra, dec, 0)); s = np.full((2 * HALF + 1,) * 2, np.nan, "float32"); i, j = int(round(x)), int(round(y)); f = e = math.nan
        a, b, u, v = max(0, j - HALF), min(d.shape[0], j + HALF + 1), max(0, i - HALF), min(d.shape[1], i + HALF + 1)
        if a < b and u < v: s[a - j + HALF:b - j + HALF, u - i + HALF:v - i + HALF] = d[a:b, u:v] * c
        if np.isfinite(d).sum() > 1000: F, E = si.flux_map(d, psf); f, e = (float(si.sample(m, np.array([x]), np.array([y]))[0]) * c for m in (F, E))
        L.append(dict(file=r["file"], mjd="%.5f" % (float(r["obsjd"]) - 2400000.5), ref="-".join((r["filtercode"], r["field"], r["ccdid"], r["qid"])), infobits=r["infobits"], x="%.1f" % x, y="%.1f" % y, size="%dx%d" % d.shape[::-1], MAGZP=hd["MAGZP"], SEEING=hd.get("SEEING", ""), flux_uJy="%.2f" % f, error_uJy="%.2f" % e)); S.append(s)
    return L, np.array(S)

def main():
    p = os.path.join(si.H, "area_verdicts.csv")
    if not os.path.exists(p): sys.exit("Run search_images.py first.")
    with open(p, encoding="utf-8") as f: V = [r for r in csv.DictReader(f) if r["kind"] == "offset" and r["verdict"] in ("confirmed", "variable source in the area", "unclear, inspect")]
    with open(os.path.join(si.H, "targets.csv"), encoding="utf-8") as f: T = {r["name"]: r for r in csv.DictReader(f)}
    ctl = {c["name"] for c in ev.P["positive_controls"]}; V = [v for v in V if v["name"].rsplit("_off", 1)[0] in ctl]; place = {c[0]: c for c in qi.centres()}; o = ev.P["null_offset_arcsec"]; shift = dict(N=(0, o), E=(o, 0), S=(0, -o), W=(-o, 0))
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as Z:
        for q in ("area_verdicts.csv", "area_sources.csv", "area_unavailable.csv"):
            if os.path.exists(os.path.join(si.H, q)): Z.write(os.path.join(si.H, q), q)
        for v in V:
            name, d = v["name"].rsplit("_off", 1); _, _, ra, dec, _, _ = place[name]; t0 = float(T[name]["peak_mjd"]); X, D = si.read(name, ra, dec, {"": shift[d]}); J = si.judge(X, *D[""], t0, float(T[name]["T_peak"]))
            print("%s: %s" % (v["name"], J["verdict"])); print("   ", J["why"])
            for k, s in enumerate(sorted(J["sources"], key=lambda s: -s["snr"])[:3]):
                a, b = si.sky(ra, dec, s["dx"] + shift[d][0], s["dy"] + shift[d][1]); L, S = stamps(name, a, b); n = "%s_%d" % (v["name"], k + 1)
                for r in L: r["day"] = "%.2f" % (float(r["mjd"]) - t0)
                t = io.StringIO(); w = csv.DictWriter(t, list(L[0])); w.writeheader(); w.writerows(L); Z.writestr(n + ".csv", t.getvalue()); t = io.BytesIO(); np.savez_compressed(t, stamps=S); Z.writestr(n + ".npz", t.getvalue())
                print("  source %d: RA %.5f Dec %.5f, best night %.1f sigma, flashes in shifted windows: %d" % (k + 1, a, b, s["snr"], s["null"]))
                for r in sorted((r for r in L if -0.25 <= float(r["day"]) <= 10), key=lambda r: float(r["day"])): print("    day %6.2f  %-13s flux %8s +- %6s uJy  infobits %s" % (float(r["day"]), r["ref"], r["flux_uJy"], r["error_uJy"], r["infobits"]))
    print("No such offset field." if not V else "Written: %s (%.1f MB)" % (OUT, os.path.getsize(OUT) / 1e6))
if __name__ == "__main__": main()

"""Turns the images of the ATLAS forced photometry server into the form that search_images.py reads.  Loads nothing.
Run:  python3 convert_atlas.py      (search_atlas.py does it by itself)

Input   <name>/**/<exposure>_diff.fits and <name>/**/job*.txt, as unpacked from the server (400 x 400 pixels of 1.86 arcsec)
Output  data/atlas_images/<name>/   <exposure>_diff.fits, <exposure>_psf.fits, index.csv

- Masked pixels (-31415) become NaN.
- World coordinates: TAN with SIP terms.  The headers also hold the same distortion as PV terms, which astropy rejects.
- Zero point: MAGZPT per second, plus 2.5 log10(EXPTIME), and flux_factor, measured on two supernovae against the server's own fluxes.
- Star shape: ATLAS gives no image of it.  It is computed from the axes maj, min and the angle phi in job*.txt.
- One reference image is one filter, camera and date of the reference sky (WPDATE)."""
import csv, glob, math, os, re, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import evaluate as ev
P, H = ev.P, ev.H; Q = P["atlas_images"]; OUT = os.path.join(H, "data", "atlas_images"); BAD = 1 << 25; MASKED = -31000
KEYS = "CRVAL1 CRVAL2 CRPIX1 CRPIX2 CD1_1 CD1_2 CD2_1 CD2_2".split()

def table(path):
    """Rows of job*.txt by exposure."""
    out = {}
    with open(path, encoding="utf-8") as f:
        head = f.readline().lstrip("#").split()
        for l in f:
            if l.strip() and l[0] != "#": r = dict(zip(head, l.split())); out[r["Obs"]] = r
    return out

def star(r, n=12):
    """Star image with the full widths maj, min (pixels) and the angle phi (degrees)."""
    y, x = np.mgrid[-n:n + 1, -n:n + 1].astype(float); a = math.radians(float(r["phi"])); u = (x * math.cos(a) + y * math.sin(a)) / float(r["maj"]); v = (-x * math.sin(a) + y * math.cos(a)) / float(r["min"])
    z = 4 * math.log(2) * (u * u + v * v); p = 1 / (1 + z + z ** 2 / 2 + z ** 3 / 6); return p / p.sum()

def header(h):
    n = fits.Header()
    for k in KEYS: n[k] = h[k]
    for k in h:
        if re.match(r"(A|B|AP|BP)_(ORDER|\d_\d)$", k): n[k] = h[k]
    n["CTYPE1"], n["CTYPE2"] = "RA---TAN-SIP", "DEC--TAN-SIP"; n["READNOI"], n["GAIN"] = 0.0, 1.0      # masked pixels are marked, there is no filled part to look for
    n["MAGZP"] = h["MAGZPT"] + 2.5 * math.log10(h["EXPTIME"] * 1.0) - 2.5 * math.log10(Q["flux_factor"]); return n

def usable(r): return float(r["mag5sig"]) >= Q["mag5sig_min"] and int(r["err"]) == Q["err"]

def convert(name, ra, dec):
    """Number of measured exposures and of images; None if the folder is not there."""
    src = os.path.join(H, name); T = {}
    for p in glob.glob(os.path.join(glob.escape(src), "**", "job*.txt"), recursive=True): T.update(table(p))
    I = {os.path.basename(p)[:-len("_diff.fits")]: p for p in glob.glob(os.path.join(glob.escape(src), "**", "*_diff.fits"), recursive=True)}
    if not T: return None
    dst = os.path.join(OUT, name); os.makedirs(dst, exist_ok=True); rows = []; half = P["area_search"]["cutout_arcsec"] / 2 / 1.86
    for o, r in sorted(T.items(), key=lambda x: float(x[1]["MJD"])):
        state, ref, mjd = "not loaded", "none", float(r["MJD"])
        if o in I:
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    with fits.open(I[o]) as f: d, h = np.array(f[0].data, "float32"), f[0].header; mjd += h["EXPTIME"] / 2 / 86400; ref = str(h["WPDATE"]).replace("-", ""); hd = header(h)
                d[d <= MASKED] = np.nan; x, y = (float(v) for v in WCS(hd).all_world2pix(ra, dec, 0)); x0, y0 = max(0, int(x - half)), max(0, int(y - half)); cut = d[y0:int(y + half) + 1, x0:int(x + half) + 1]
                if min(cut.shape) < 30: raise ValueError
                hd["CRPIX1"] -= x0; hd["CRPIX2"] -= y0
                fits.PrimaryHDU(cut, hd).writeto(os.path.join(dst, o + "_diff.fits"), overwrite=True); fits.PrimaryHDU(star(r)).writeto(os.path.join(dst, o + "_psf.fits"), overwrite=True); state = "ok"
            except (OSError, ValueError, KeyError, TypeError) as e: state = "unreadable"; print("  %s: %s %s" % (o, type(e).__name__, e))
        rows.append(dict(field=ref, ccdid=o[:3], qid="1", filtercode="a" + r["F"], imgtypecode="o", obsjd="%.6f" % (mjd + 2400000.5), filefracday="", infobits=0 if usable(r) else BAD, file=o, state=state))
    with open(os.path.join(dst, "index.csv"), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    return len(rows), sum(r["state"] == "ok" for r in rows)

def places():
    """name, kind, ra, dec, mjd_min, mjd_max.  Controls are searched around the place listed by the TESS search, not the published one."""
    listed = {c["name"]: (c["ra_deg"], c["dec_deg"]) for c in P["positive_controls"]}
    with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f: return [(r["name"], r["kind"], *listed.get(r["name"], (float(r["ra_deg"]), float(r["dec_deg"]))), float(r["mjd_min"]), float(r["mjd_max"])) for r in csv.DictReader(f)]

def main():
    for name, kind, ra, dec, _, _ in places():
        if kind == "event" and not P["frozen_on"]: continue
        n = convert(name, ra, dec); print("%s: %s" % (name, "no folder with images" if n is None else "%d exposures, %d images" % n), flush=True)
if __name__ == "__main__": main()

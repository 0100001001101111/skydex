"""Searches the ATLAS difference images for light anywhere within radius_arcsec of each place, by the rules of prereg.json.
Needs: numpy, astropy.   Run:  python3 search_atlas.py       Loads nothing.

The search itself is search_images.py, unchanged from the ZTF part.  Two things differ, both fixed in prereg.json:
- null_time_uses_scaled_errors: a night of the shifted windows counts as a flash by the same scaled errors as a detection.  ATLAS
  images show changing remains at the cores of bright galaxies.  By the unscaled errors a real supernova beside such a core
  (control SN2018fpm) would count as a variable source.
- An exposure for which the finished delivery of the server holds no image is "unavailable", not missing.  As in the ZTF part it is
  listed in area_unavailable.csv, and in the detection window it rules out the verdict "refuted".
Writes  area_verdicts.csv, area_sources.csv, area_unavailable.csv (see search_images.py) and
        nights.csv   every night in the detection window, for the report only"""
import csv, math, os, warnings
import numpy as np
import convert_atlas as ca, evaluate as ev, query_atlas_images as qa, query_ztf_images as qi, search_images as si
P, A, H = ev.P, ev.P["area_search"], ev.H; unscaled, plain_gaps = si.null_count, si.gaps
warnings.filterwarnings("ignore")

def null_count(N, npl, t0, quiet_until):
    """search_images.null_count with the scaled errors."""
    return unscaled([dict(n, snr_raw=n["snr"], s_raw=n["s"]) for n in N], npl, t0, quiet_until)

def gaps(name, t0):
    G, n = plain_gaps(name, t0); done = qa.load().get(name, {}).get("done")
    with open(os.path.join(qi.OUT, name, "index.csv"), encoding="utf-8") as f: absent = {r["file"] for r in csv.DictReader(f) if r["state"] == "not loaded"}
    return [dict(g, counts_as="unavailable") if done and n <= P["atlas_images"]["images_per_request_max"] and g["file"] in absent else g for g in G], n

def nights():
    """Depth and brightest place of every night, including single flashes that no rule reports."""
    with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f: T = {r["name"]: r for r in csv.DictReader(f)}
    ctl = {c["name"]: c for c in P["positive_controls"]}; gx, gy = si.grid(); out = []; m = P["colour_margin_mag"]
    for name, kind, ra, dec, _, _ in qi.centres():
        if not os.path.exists(os.path.join(qi.OUT, name, "index.csv")): continue
        t0, Tm = float(T[name]["peak_mjd"]), float(T[name]["T_peak"]); X, D = si.read(name, ra, dec, {"": (0, 0)})
        if not X: continue
        N, _ = si.nights(X, *D[""], t0, ctl[name]["quiet_until_days"] if name in ctl else None)
        for n in sorted(ev.window(N, t0, P["detection_window_days"]), key=lambda n: n["mjd"]):
            if not np.isfinite(n["snr"]).any(): continue
            i = int(np.nanargmax(n["snr"])); day = n["mjd"] - t0; core = P["core_window_days"][0] <= day <= P["core_window_days"][1]; e = float(np.nanmedian(n["e"]))
            out.append(dict(name=name, day="%.2f" % day, filter=n["filt"], exposures=int(n["n"].max()), core="yes" if core else "no", expected_mag="%.2f" % (Tm + P["expected_fade_in_core_mag"] + m[n["filt"]]) if core else "", limit_8sigma_mag="%.2f" % (ev.ZP - 2.5 * math.log10(A["expected_snr_min"] * e)), highest_snr="%.1f" % n["snr"][i], offset_east_arcsec="%.1f" % gx[i], offset_north_arcsec="%.1f" % gy[i], shape="%.2f" % si.likeness(name, [X[k]["file"] for k in n["idx"]], *si.sky(ra, dec, gx[i], gy[i])) if n["snr"][i] >= P["night_snr_min"] else ""))
    if out:
        with open(os.path.join(H, "nights.csv"), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)

def main():
    assert P["atlas_images"]["null_time_uses_scaled_errors"]
    qi.OUT = ca.OUT; qi.centres = lambda: [c for c in ca.places() if c[1] != "event" or P["frozen_on"]]; si.null_count, si.gaps = null_count, gaps
    ca.main(); si.main(); nights()
if __name__ == "__main__": main()

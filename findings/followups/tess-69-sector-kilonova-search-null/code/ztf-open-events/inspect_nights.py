"""Single bright exposures in the detection window, which the frozen rules neither confirm nor report.  For the report only:
changes no verdict and no rule, loads nothing.   Run:  python3 inspect_nights.py
Written after the verdicts were known.

For every event night with at least night_snr_min sigma somewhere in the area: the place, the likeness to a star and the
light curve there.  For comparison it counts how often nights far from the event (quiet_days) show the same.
Writes  bright_nights.csv, bright_nights_lightcurves.csv, core_map.csv (refuted events: how deep the first day is at every place) and inspect_nights.zip with these tables and small images."""
import csv, io, math, os, sys, zipfile
import numpy as np
import evaluate as ev, inspect_sources as ins, query_ztf_images as qi, search_images as si
P, A, H = ev.P, ev.P["area_search"], ev.H

def bright(name, ra, dec, X, N, gx, gy, days, t0):
    """The best place of each night in which something reaches night_snr_min."""
    out = []
    for n in N:
        day = n["mjd"] - t0
        if not days(day) or not np.isfinite(n["snr"]).any(): continue
        i = int(np.nanargmax(n["snr"])); s = float(n["snr"][i])
        if s >= P["night_snr_min"]: out.append(dict(name=name, day="%.2f" % day, filter=n["filt"], exposures=int(n["n"][i]), snr="%.1f" % s, mag="%.2f" % (ev.ZP - 2.5 * math.log10(float(n["f"][i]))), offset_east_arcsec="%.1f" % gx[i], offset_north_arcsec="%.1f" % gy[i], shape="%.2f" % si.likeness(name, [X[k]["file"] for k in n["idx"]], *si.sky(ra, dec, gx[i], gy[i]))))
    return out

def main():
    with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f: T = {r["name"]: r for r in csv.DictReader(f)}
    gx, gy = si.grid(); R = []; L = []; M = []; lo, hi = P["detection_window_days"]
    with zipfile.ZipFile(os.path.join(H, "inspect_nights.zip"), "w", zipfile.ZIP_DEFLATED) as Z:
        for name, kind, ra, dec, _, _ in qi.centres():
            if kind != "event" or not os.path.exists(os.path.join(qi.OUT, name, "index.csv")): continue
            t0 = float(T[name]["peak_mjd"]); X, D = si.read(name, ra, dec, {"": (0, 0)})
            if not X: continue
            with np.errstate(all="ignore"):
                N, _ = si.nights(X, *D[""], t0, None); W = bright(name, ra, dec, X, N, gx, gy, lambda d: lo <= d <= hi, t0); q = [n for n in N if ev.in_quiet(n["mjd"] - t0, None)]; Q = bright(name, ra, dec, X, q, gx, gy, lambda d: True, t0)
            m = P["colour_margin_mag"]; core = [n for n in ev.window(N, t0, P["core_window_days"]) if n["filt"] in m]; ex = si.excluded(N, len(gx), t0, float(T[name]["T_peak"]))
            if core and ex.mean() >= A["excluded_area_min"]:          # how close did the places come that are not excluded?
                for n in core: need = ev.flux(float(T[name]["T_peak"]) + P["expected_fade_in_core_mag"] + m[n["filt"]]); M += [dict(name=name, day="%.2f" % (n["mjd"] - t0), filter=n["filt"], offset_east_arcsec="%.1f" % gx[i], offset_north_arcsec="%.1f" % gy[i], expected_sigma="%.2f" % (need / n["e"][i]), measured_sigma="%.2f" % n["snr"][i], excluded="yes" if ex[i] else "no") for i in range(len(gx))]
            good = sum(float(r["shape"]) >= A["shape_min"] for r in Q); print("%-11s nights with a bright place: %d of %d in the detection window; for comparison %d of %d quiet nights, %d of them shaped like a star" % (name, len(W), len(ev.window(N, t0, (lo, hi))), len(Q), len(q), good), flush=True)
            R += [dict(r, when="detection window") for r in W] + [dict(r, when="quiet") for r in Q]
            for k, r in enumerate(W):
                print("    day %s %s: %s sigma, mag %s, shape %s, at E %s N %s arcsec" % tuple(r[c] for c in ("day", "filter", "snr", "mag", "shape", "offset_east_arcsec", "offset_north_arcsec")), flush=True)
                a, S = ins.stamps(name, *si.sky(ra, dec, float(r["offset_east_arcsec"]), float(r["offset_north_arcsec"]))); t = io.BytesIO(); np.savez_compressed(t, stamps=S); Z.writestr("%s_%d.npz" % (name, k + 1), t.getvalue())
                L += [dict(name=name, place=k + 1, file=c["file"], day="%.2f" % (float(c["mjd"]) - t0), ref=c["ref"], infobits=c["infobits"], seeing=c["SEEING"], flux_uJy=c["flux_uJy"], error_uJy=c["error_uJy"]) for c in a]
        for n, rows, head in (("bright_nights.csv", R, "name when day filter exposures snr mag offset_east_arcsec offset_north_arcsec shape"), ("bright_nights_lightcurves.csv", L, "name place file day ref infobits seeing flux_uJy error_uJy"), ("core_map.csv", M, "name day filter offset_east_arcsec offset_north_arcsec expected_sigma measured_sigma excluded")):
            with open(os.path.join(H, n), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, fieldnames=head.split()); w.writeheader(); w.writerows(rows)
            Z.write(os.path.join(H, n), n)
    print("Please send inspect_nights.zip (%.1f MB)." % (os.path.getsize(os.path.join(H, "inspect_nights.zip")) / 1e6))
if __name__ == "__main__": main()

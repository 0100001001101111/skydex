"""Details of the frozen ZTF verdicts, for the report only.  Changes no verdict and no rule; uses the functions and thresholds
of search_images.py and prereg.json as they were frozen.  Loads nothing from the archive.   Run:  python3 report_events.py
Written after the verdicts were known.

Writes  event_nights.csv    every night of every event in the detection window: filter, day, depth, share of the area excluded
        event_summary.csv   per event: verdict, share of the area excluded, and the secondary test of prereg.json (fading like a
                            kilonova, day 1 to 10, secondary_kn_*), which is only reported
        open_places.csv     for refuted events: the places of the area that are NOT excluded, with the reason
        event_report.zip    these tables and the images of the detection window of the refuted events"""
import csv, math, os, sys, zipfile
import numpy as np
import evaluate as ev, query_ztf_images as qi, search_images as si
P, A, H = ev.P, ev.P["area_search"], ev.H

def expected(n, t0, T, secondary):
    """Flux that has to be seen in this night, or None if the filter has no rule."""
    f = n["filt"]
    if f not in P["colour_margin_mag"]: return None
    fade = P["secondary_kn_fade_mag_per_day"][f] * (n["mjd"] - t0) if secondary else P["expected_fade_in_core_mag"]
    return ev.flux(T + fade + P["colour_margin_mag"][f])

def out(n, need):
    """The rule of search_images.excluded for one night, in parts: deep enough, and nothing bright there."""
    return need >= A["expected_snr_min"] * n["e"], (n["snr"] < P["night_snr_min"]) & (n["snr"] > -P["night_snr_min"])

def details(name, X, F, E, t0, T):
    gx, gy = si.grid(); npl = len(gx); N, _ = si.nights(X, F, E, t0, None); rows = []; ex2 = np.zeros(npl, bool)
    core = ev.window(N, t0, P["core_window_days"]); first = np.zeros(npl, bool); deep_any = first.copy(); seen_any = first.copy()
    with np.errstate(all="ignore"):
        for n in sorted(ev.window(N, t0, P["detection_window_days"]), key=lambda n: n["mjd"]):
            day = n["mjd"] - t0; is_core = any(n is c for c in core); second = P["secondary_kn_window_days"][0] <= day <= P["secondary_kn_window_days"][1]; r = dict(name=name, day="%.2f" % day, filter=n["filt"], exposures=int(n["n"].max()), core="yes" if is_core else "no", limit_5sigma_mag="%.2f" % (ev.ZP - 2.5 * math.log10(5 * float(np.nanmedian(n["e"])))) if np.isfinite(n["e"]).any() else "", area_with_data="%.3f" % np.isfinite(n["f"]).mean(), highest_snr="%.1f" % np.nanmax(n["snr"]) if np.isfinite(n["snr"]).any() else "", expected_mag="", area_excluded="", secondary_expected_mag="", secondary_area_excluded="")
            for use, pre in ((is_core, ""), (second, "secondary_")):
                need = expected(n, t0, T, pre != "") if use else None
                if need is None: continue
                d, q = out(n, need); r[pre + "expected_mag"] = "%.2f" % (ev.ZP - 2.5 * math.log10(need)); r[pre + "area_excluded"] = "%.3f" % (d & q).mean()
                if pre: ex2 |= d & q
                else: first |= d & q; deep_any |= d; seen_any |= np.isfinite(n["f"])
            rows.append(r)
    left = [dict(name=name, offset_east_arcsec="%.1f" % gx[i], offset_north_arcsec="%.1f" % gy[i], reason="no data" if not seen_any[i] else "not deep enough" if not deep_any[i] else "light or dark remains above the threshold") for i in np.flatnonzero(~first)] if core else []
    return rows, left, float(first.mean()), float(ex2.mean())

def write(name, rows, head):
    with open(os.path.join(H, name), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, fieldnames=head); w.writeheader(); w.writerows(rows)

def main():
    if not P["frozen_on"]: sys.exit("frozen_on is not set in prereg.json. This is not the frozen folder; nothing was done.")
    with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f: T = {r["name"]: r for r in csv.DictReader(f)}
    with open(os.path.join(H, "area_verdicts.csv"), encoding="utf-8") as f: V = {r["name"]: r for r in csv.DictReader(f)}
    R = []; L = []; S = []; pics = []
    for name, kind, ra, dec, _, _ in qi.centres():
        if kind != "event" or name not in V: continue
        t0, Tm = float(T[name]["peak_mjd"]), float(T[name]["T_peak"]); X, D = si.read(name, ra, dec, {"": (0, 0)})
        rows, left, a, b = details(name, X, *D[""], t0, Tm) if X else ([], [], 0.0, 0.0); v = V[name]["verdict"]; R += rows
        if "%.3f" % a != V[name]["area_excluded"]: sys.exit("%s: %.3f here, %s in area_verdicts.csv. Please send this message." % (name, a, V[name]["area_excluded"]))
        S.append(dict(name=name, verdict=v, area_excluded="%.3f" % a, secondary_area_excluded="%.3f" % b, secondary_reaches_limit="yes" if b >= A["excluded_area_min"] else "no", nights=len(rows), first_night_day=rows[0]["day"] if rows else ""))
        if v == "refuted": L += left; lo, hi = P["detection_window_days"]; pics += [os.path.join("data", "ztf_images", name, x["file"] + e) for x in X if lo <= x["mjd"] - t0 <= hi for e in ("_diff.fits", "_psf.fits")]
        print("%-11s %-13s nights %2d, first on day %5s, area excluded %.3f, secondary test %.3f" % (name, v, len(rows), S[-1]["first_night_day"] or "-", a, b), flush=True)
    write("event_nights.csv", R, "name day filter exposures core limit_5sigma_mag area_with_data highest_snr expected_mag area_excluded secondary_expected_mag secondary_area_excluded".split()); write("open_places.csv", L, "name offset_east_arcsec offset_north_arcsec reason".split()); write("event_summary.csv", S, "name verdict area_excluded secondary_area_excluded secondary_reaches_limit nights first_night_day".split())
    with zipfile.ZipFile(os.path.join(H, "event_report.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for n in ["event_nights.csv", "open_places.csv", "event_summary.csv"] + pics: z.write(os.path.join(H, n), n)
    print("Please send event_report.zip (%.1f MB)." % (os.path.getsize(os.path.join(H, "event_report.zip")) / 1e6))
if __name__ == "__main__": main()

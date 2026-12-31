"""Details of the ATLAS verdicts, for the report only.  Changes no verdict and no rule, loads nothing.
Run after search_atlas.py:  python3 report_atlas.py        Written after the verdicts were known.
Writes atlas_report.zip:
  core_map.csv      events with a refuted area: expected and measured sigma of every core night at every place of the grid
  bright.csv        every night with at least night_snr_min sigma, in the detection window and, for comparison, in the quiet time,
                    for the events and for offset fields that are confirmed or unclear
  lightcurves.csv   light curve at the bright places of the detection window, and *.npz small images there
  the tables of search_atlas.py"""
import csv, io, math, os, sys, time, warnings, zipfile
import numpy as np
import convert_atlas as ca, evaluate as ev, inspect_sources as ins, query_ztf_images as qi, search_images as si
P, A, H = ev.P, ev.P["area_search"], ev.H; warnings.filterwarnings("ignore"); np.seterr(all="ignore")
def say(s): print(time.strftime("%H:%M:%S ") + s, flush=True)
def rows(name):
    with open(os.path.join(H, name), encoding="utf-8") as f: return list(csv.DictReader(f))

def main():
    qi.OUT = ca.OUT; V = {r["name"]: r for r in rows("area_verdicts.csv")}; T = {r["name"]: r for r in rows("targets.csv")}; gx, gy = si.grid(); d = P["null_offset_arcsec"]; M = []; B = []; L = []; lo, hi = P["detection_window_days"]; m = P["colour_margin_mag"]
    with zipfile.ZipFile(os.path.join(H, "atlas_report.zip"), "w", zipfile.ZIP_DEFLATED) as Z:
        for name, kind, ra, dec, _, _ in ca.places():
            if kind != "event" or name not in V: continue
            fields = {"": (0, 0)}; fields.update({k: o for k, o in (("_offN", (0, d)), ("_offE", (d, 0)), ("_offS", (0, -d)), ("_offW", (-d, 0))) if V[name + k]["verdict"] in ("confirmed", "unclear, inspect", "variable source in the area")})
            t0, Tm = float(T[name]["peak_mjd"]), float(T[name]["T_peak"]); X, D = si.read(name, ra, dec, fields); say("%s: %s" % (name, ", ".join(k.strip("_") or "event" for k in fields)))
            if not X: continue
            for k, (ox, oy) in fields.items():
                N, npl = si.nights(X, *D[k], t0, None); ex = si.excluded(N, npl, t0, Tm)
                if "%.3f" % ex.mean() != V[name + k]["area_excluded"]: sys.exit("%s: %.3f here, %s in area_verdicts.csv. Please send this message." % (name + k, ex.mean(), V[name + k]["area_excluded"]))
                if ex.any():
                    for n in ev.window(N, t0, P["core_window_days"]):
                        if n["filt"] not in m: continue
                        need = ev.flux(Tm + P["expected_fade_in_core_mag"] + m[n["filt"]]); M += [dict(name=name + k, day="%.2f" % (n["mjd"] - t0), filter=n["filt"], east="%.1f" % gx[i], north="%.1f" % gy[i], expected_sigma="%.2f" % (need / n["e"][i]), measured_sigma="%.2f" % n["snr"][i], single_3sigma=int(n["s"][i]), excluded=int(ex[i])) for i in range(npl)]
                c = 0
                for n in N:
                    day = n["mjd"] - t0; inside = lo <= day <= hi
                    if not (inside or ev.in_quiet(day, None)) or not np.isfinite(n["snr"]).any(): continue
                    i = int(np.nanargmax(n["snr"])); s = float(n["snr"][i])
                    if s < P["night_snr_min"]: continue
                    a, b = si.sky(ra, dec, gx[i] + ox, gy[i] + oy); B.append(dict(name=name + k, when="detection window" if inside else "quiet", day="%.2f" % day, filter=n["filt"], exposures=int(n["n"][i]), single_3sigma=int(n["s"][i]), snr="%.1f" % s, flux_uJy="%.0f" % n["f"][i], east="%.1f" % gx[i], north="%.1f" % gy[i], ra="%.5f" % a, dec="%.5f" % b, shape="%.2f" % si.likeness(name, [X[j]["file"] for j in n["idx"]], a, b)))
                    if not inside or c >= 3: continue
                    c += 1; lc, S = ins.stamps(name, a, b); q = "%s%s_%d" % (name, k, c); L += [dict(place=q, file=x["file"], day="%.2f" % (float(x["mjd"]) - t0), ref=x["ref"], usable=int(int(x["infobits"]) == 0), flux_uJy=x["flux_uJy"], error_uJy=x["error_uJy"]) for x in lc]
                    t = io.BytesIO(); near = [j for j, x in enumerate(lc) if -12 <= float(x["mjd"]) - t0 <= 15]; np.savez_compressed(t, stamps=S[near, 10:41, 10:41], files=np.array([lc[j]["file"] for j in near])); Z.writestr(q + ".npz", t.getvalue())
        for n, R in (("core_map.csv", M), ("bright.csv", B), ("lightcurves.csv", L)):
            s = io.StringIO()
            if R: w = csv.DictWriter(s, fieldnames=list(R[0])); w.writeheader(); w.writerows(R)
            Z.writestr(n, s.getvalue())
        for n in ("area_verdicts.csv", "area_sources.csv", "area_unavailable.csv", "nights.csv"): Z.write(os.path.join(H, n), n)
    say("Done: atlas_report.zip (%.1f MB)" % (os.path.getsize(os.path.join(H, "atlas_report.zip")) / 1e6))
if __name__ == "__main__": main()

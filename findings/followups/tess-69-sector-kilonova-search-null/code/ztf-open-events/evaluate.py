"""Applies the frozen rules of prereg.json to the downloaded light curves.  Standard library only.
Run:  python evaluate.py

Writes  verdicts.csv  one verdict per event and positive control
        controls.csv  positive controls and offset positions, with the verdict after an artificial flash is added
        nights.csv    every night of every target
        quality.csv   how many measurements each filter removed

Verdicts for events
  confirmed                      light at the place in the detection window, and a quiet place otherwise
  variable source at the place   light in the detection window, but also in the shifted time windows
  unclear, inspect               a bright measurement that does not meet the rules for a detection
  dark at the listed point       as "refuted" below, but only for the listed point.  The listed places are 10 arcsec off
                                 on average, so a point measurement refutes no event (prereg: point_photometry_can_refute).
                                 The verdict for the whole area comes from search_images.py.
  refuted                        a night in the core window was deep enough AND its measured flux is below the expected light
  not testable                   none of these, or declared in prereg.json before the data were requested
  no data yet                    nothing downloaded"""
import csv, json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(H, "prereg.json"), encoding="utf-8") as _f: P = json.load(_f)
ZP = 23.9                                    # all fluxes are converted to microjansky (AB)

def flux(mag): return 10 ** (-0.4 * (mag - ZP))
def median(x): x = sorted(x); n = len(x); return (x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2)
def robust_sd(x): m = median(x); return 1.4826 * median([abs(v - m) for v in x])

# ---------------------------------------------------------------- reading
# One measurement = dict(mjd, filt, f, e, ref, bad).  ref names the reference image (own baseline each);
# bad is the reason a quality filter rejected it, or "".
def atlas(path):
    Q = P["atlas_quality"]; out = []; col = None; n = 0
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            p = line.split()
            if line.startswith("###"):
                col = [c.lstrip("#") for c in p]
                lack = [c for c in ("MJD", "uJy", "duJy", "F", "err", "chi/N", "x", "y", "maj", "min", "apfit", "mag5sig", "Sky") if c not in col]
                if lack: sys.exit("%s: columns missing: %s" % (path, ", ".join(lack)))
                continue
            if not p or line.startswith("#"): continue
            n += 1
            if not col or len(p) < len(col): continue
            d = dict(zip(col, p))
            try: v = {k: float(d[k]) for k in ("MJD", "uJy", "duJy", "err", "chi/N", "x", "y", "maj", "min", "apfit", "mag5sig", "Sky")}
            except ValueError: continue
            if not all(map(math.isfinite, v.values())) or v["duJy"] <= 0: continue
            bad = ("error code" if v["err"] != Q["err"] else "flux error" if v["duJy"] >= Q["max_duJy"]
                   else "chip edge" if not all(Q["xy_min"] < v[k] < Q["xy_max"] for k in "xy")
                   else "image shape" if not all(Q["axis_min_px"] < v[k] < Q["axis_max_px"] for k in ("maj", "min"))
                   else "aperture correction" if not Q["apfit_min"] < v["apfit"] < Q["apfit_max"]
                   else "cloud" if v["mag5sig"] <= Q["mag5sig_min"] else "bright sky" if v["Sky"] <= Q["sky_min"]
                   else "chi2" if v["chi/N"] > Q["max_reduced_chi2"] else "")
            ref = "atlas-%s-%d" % (d["F"], sum(v["MJD"] >= c for c in P["baseline"]["atlas_reference_changes_mjd"]))
            out.append(dict(mjd=v["MJD"], filt=d["F"], f=v["uJy"], e=v["duJy"], ref=ref, bad=bad))
    if n and not out: sys.exit("%s: %d lines, none readable. The file format differs from the documentation." % (path, n))
    return out

def ztf(path):
    Q = P["ztf_quality"]; out = []; col = []; done = False; n = 0
    need = ("field", "ccdid", "qid", "filter", "infobitssci", "scisigpix", "zpdiff", "jd", "forcediffimflux", "forcediffimfluxunc", "forcediffimchisq", "procstatus")
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if not done:                     # the list of column names may have a leading # and may run over several lines
                names = [x.strip() for x in line.lstrip("# ").split(",") if x.strip()]
                if (not col and names[:2] == ["index", "field"]) or (col and names): col += names
                if col and col[-1] == "procstatus": done = True
                continue
            if line.startswith("#") or not line.strip(): continue
            n += 1; p = line.split()
            if len(p) != len(col): p = [x.strip() for x in line.split(",")]
            if len(p) != len(col): continue
            d = dict(zip(col, p))
            try: v = {k: float(d[k]) for k in ("infobitssci", "scisigpix", "zpdiff", "jd", "forcediffimflux", "forcediffimfluxunc", "forcediffimchisq")}
            except ValueError: continue      # "null"
            if not all(map(math.isfinite, v.values())) or v["forcediffimfluxunc"] <= 0 or v["forcediffimflux"] <= -99998: continue
            codes = [int(float(x)) for x in d["procstatus"].split(",") if x.strip().replace(".", "").isdigit()]
            bad = ("processing status" if any(c in Q["reject_procstatus"] for c in codes) else "image quality bits" if v["infobitssci"] != Q["infobitssci"]
                   else "background noise" if v["scisigpix"] > Q["max_scisigpix"] else "chi2" if v["forcediffimchisq"] > Q["max_reduced_chi2"] else "")
            k = 10 ** (-0.4 * (v["zpdiff"] - ZP)); flt = d["filter"].replace("ZTF_", "").lower()[:1]
            out.append(dict(mjd=v["jd"] - 2400000.5, filt=flt, f=v["forcediffimflux"] * k, e=v["forcediffimfluxunc"] * k,
                            ref="ztf-%s-%s-%s-%s" % (flt, d["field"], d["ccdid"], d["qid"]), bad=bad))
    if not done: sys.exit("%s: no complete list of column names found. The file format differs from the documentation." % path)
    lack = [c for c in need if c not in col]
    if lack: sys.exit("%s: columns missing: %s" % (path, ", ".join(lack)))
    if n and not out: print("note: %s has %d lines, none with a usable value" % (path, n))
    return out

# ---------------------------------------------------------------- baseline and nights
def in_quiet(dt, quiet_until):
    """Events: outside quiet_days.  Positive controls: only before the explosion (quiet_until)."""
    a, b = P["baseline"]["quiet_days"]
    return dt <= quiet_until if quiet_until is not None else (dt <= a or dt >= b)

def groups(obs):
    """Exposures of one filter taken within night_gap_days of each other."""
    out = []
    for flt in sorted({o["filt"] for o in obs}):
        g = []
        for o in sorted((o for o in obs if o["filt"] == flt), key=lambda o: o["mjd"]):
            if g and o["mjd"] - g[-1]["mjd"] > P["night_gap_days"]: out.append(g); g = []
            g.append(o)
        if g: out.append(g)
    return out

def mean(g):
    w = [1 / o["e"] ** 2 for o in g]; return sum(a * o["f"] for a, o in zip(w, g)) / sum(w), sum(w) ** -0.5

def calibrate(obs, t0, quiet_until=None):
    """Subtracts the quiet level of each reference image and scales the errors to the scatter seen there.
    Without enough quiet exposures the measurement keeps base=False and can neither confirm nor refute."""
    out = []
    for ref in sorted({o["ref"] for o in obs}):
        S = [o for o in obs if o["ref"] == ref]; q = [o for o in S if not o["bad"] and in_quiet(o["mjd"] - t0, quiet_until)]
        if len(q) < P["baseline"]["min_exposures"]:
            out += [dict(o, base=False, scale=1.0, eb=0.0) for o in S]; continue
        lev = median([o["f"] for o in q]); chi = [(o["f"] - lev) / o["e"] for o in q]; scale = max(1.0, robust_sd(chi))
        N = [mean(g) for g in groups(q)]
        if len(N) >= 5: scale = max(scale, robust_sd([(f - lev) / e for f, e in N]))
        eb = 1.2533 * scale * median([o["e"] for o in q]) / math.sqrt(len(q))
        out += [dict(o, f=o["f"] - lev, base=True, scale=scale, eb=eb) for o in S]
    return out

def night(g):
    f, e0 = mean(g); sc = max(o["scale"] for o in g); e = math.hypot(e0 * sc, max(o["eb"] for o in g))
    return dict(mjd=sum(o["mjd"] for o in g) / len(g), filt=g[0]["filt"], n=len(g), f=f, e=e, snr=f / e, snr_raw=f / e0, base=g[0]["base"],
                singles=sum(o["f"] / (o["e"] * o["scale"]) >= P["single_snr_min"] for o in g), singles_raw=sum(o["f"] / o["e"] >= P["single_snr_min"] for o in g),
                lim5=ZP - 2.5 * math.log10(5 * e), mag=ZP - 2.5 * math.log10(f) if f > 0 else None)

def nights(cal):
    good = [o for o in cal if not o["bad"]]
    return [night(g) for b in (True, False) for g in groups([o for o in good if o["base"] is b])]

# ---------------------------------------------------------------- rules
def window(N, t0, w): return [n for n in N if w[0] <= n["mjd"] - t0 <= w[1]]
def is_multi(n, raw=False):
    s, k = (n["snr_raw"], n["singles_raw"]) if raw else (n["snr"], n["singles"])
    return n["base"] and n["n"] >= P["single_exposures_min"] and s >= P["night_snr_min"] and k >= P["single_exposures_min"]
def is_single(n, raw=False): return n["base"] and n["n"] < P["single_exposures_min"] and (n["snr_raw"] if raw else n["snr"]) >= P["night_snr_min"]

def detected(N, raw=False):
    """Several exposures in one night, or single exposures in several nights or filters."""
    a = [n for n in N if is_multi(n, raw)]; b = [n for n in N if is_single(n, raw)]
    return a + b if a or len(b) >= P["single_groups_confirm_min"] else []

def count_nights(N):
    t = sorted(n["mjd"] for n in N); return sum(i == 0 or t[i] - t[i - 1] > 0.4 for i in range(len(t)))

def null_nights(N, t0, quiet_until=None):
    """Different nights with a detection where nothing should be.  Unscaled errors, so that a variable source shows."""
    if quiet_until is not None: hit = [n for n in N if n["mjd"] - t0 <= quiet_until and (is_multi(n, True) or is_single(n, True))]
    else:
        a, b = P["detection_window_days"]; hit = []
        for s in P["null_time_shifts_days"]: hit += detected(window(N, t0 + s, (a, b)), True)
    return count_nights(hit)

def below(n, limit_mag):
    """Deep enough for limit_mag, and the measured flux itself is below it."""
    return n["base"] and n["lim5"] >= limit_mag and n["f"] + P["refute_flux_sigma"] * n["e"] < flux(limit_mag) and n["snr"] >= P["refute_min_snr"]

def decisive(N, t0, T):
    m = P["colour_margin_mag"]
    return [n for n in window(N, t0, P["core_window_days"]) if n["filt"] in m and below(n, T + P["expected_fade_in_core_mag"] + m[n["filt"]])]

def decisive_kn(N, t0, T):
    r = P["secondary_kn_fade_mag_per_day"]
    return [n for n in window(N, t0, P["secondary_kn_window_days"]) if n["filt"] in r and below(n, T + r[n["filt"]] * (n["mjd"] - t0) + P["colour_margin_mag"][n["filt"]])]

def unclear(cal, N, t0):
    W = window(N, t0, P["detection_window_days"]); why = []
    if any(is_single(n) for n in W): why.append("one bright single exposure")
    if any(n["base"] and n["n"] >= P["single_exposures_min"] and n["snr"] >= P["night_snr_min"] and not is_multi(n) for n in W): why.append("bright night, but not in two exposures")
    if any(not n["base"] and n["snr"] >= P["night_snr_min"] for n in W): why.append("bright, but no baseline")
    if any(o["bad"] and o["f"] / (o["e"] * o["scale"]) >= P["night_snr_min"] for o in window(cal, t0, P["core_window_days"])): why.append("bright exposure removed by a quality filter")
    return why

def judge(obs, t0, T, quiet_until=None):
    cal = calibrate(obs, t0, quiet_until); N = nights(cal)
    det = detected(window(N, t0, P["detection_window_days"])); dec = decisive(N, t0, T); nul = null_nights(N, t0, quiet_until); why = []
    if det: v = "confirmed" if nul <= P["null_time_max_nights_clean"] else "variable source at the place"
    else:
        why = unclear(cal, N, t0); v = "unclear, inspect" if why else "refuted" if dec else "not testable"
    return dict(verdict=v, N=N, det=det, dec=dec, null=nul, why=why)

def with_flash(obs, t0, T):
    """Adds the faintest light the plan expects: listed brightness plus colour margin, fading at the expected rate."""
    m = P["colour_margin_mag"]; a = P["core_window_days"][0]; out = []
    for o in obs:
        dt = o["mjd"] - t0; add = 0.0
        if dt >= a and o["filt"] in m: add = flux(T + m[o["filt"]] + P["expected_fade_in_core_mag"] * max(dt, 0.0) / P["core_window_days"][1])
        out.append(dict(o, f=o["f"] + add))
    return out

# ---------------------------------------------------------------- main
def load(name, want_ztf):
    obs = []; have = []; lack = []
    for svc, reader in (("atlas", atlas), ("ztf", ztf)):
        p = os.path.join(H, "data", svc, name)
        if os.path.exists(p + ".txt"): obs += reader(p + ".txt"); have.append(svc)
        elif os.path.exists(p + ".empty"): have.append(svc)
        elif svc == "atlas" or want_ztf: lack.append(svc)
    return obs, have, lack

def save(fn, rows, keys):
    with open(os.path.join(H, fn), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys, restval="", extrasaction="ignore"); w.writeheader(); w.writerows(rows)

def main():
    with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f: T = list(csv.DictReader(f))
    quiet = {c["name"]: c["quiet_until_days"] for c in P["positive_controls"]}; V = []; NI = []; QU = []
    for r in T:
        if r["kind"] == "positive" and r["query"] != "yes": continue          # control for the ZTF image search only
        row = dict(name=r["name"], kind=r["kind"], parent=r["parent"]); V.append(row)
        if r["query"] != "yes": row.update(verdict="not testable", note="declared before the request: " + P["declared_not_testable"][r["parent"] or r["name"]]); continue
        obs, have, lack = load(r["name"], r["ztf"] == "yes"); row["missing"] = "+".join(lack)
        if not have: row["verdict"] = "no data yet"; continue
        t0 = float(r["peak_mjd"]); Tm = float(r["T_peak"]); J = judge(obs, t0, Tm, quiet.get(r["name"])); N = J["N"]; core = window(N, t0, P["core_window_days"])
        row.update(verdict=J["verdict"], note="; ".join(J["why"]), surveys="+".join(have), nights_total=len(N), nights_in_core=len(core), decisive_nights=len(J["dec"]), detections=len(J["det"]),
                   null_time_nights=J["null"], secondary_kn_decisive_nights=len(decisive_kn(N, t0, Tm)),
                   brightest_detection_mag="%.2f" % min(n["mag"] for n in J["det"]) if J["det"] else "", deepest_core_limit="%.2f" % max(n["lim5"] for n in core) if core else "")
        if r["kind"] == "offset": row["verdict_with_flash"] = judge(with_flash(obs, t0, Tm), t0, Tm)["verdict"]
        NI += [dict(name=r["name"], days_from_peak="%.3f" % (n["mjd"] - t0), filt=n["filt"], exposures=n["n"], flux_uJy="%.2f" % n["f"], error_uJy="%.2f" % n["e"], snr="%.2f" % n["snr"], limit_5sigma="%.2f" % n["lim5"],
                    mag="%.2f" % n["mag"] if n["mag"] and n["snr"] >= 3 else "", baseline="yes" if n["base"] else "no") for n in N]
        c = {}
        for o in obs: c[o["bad"] or "kept"] = c.get(o["bad"] or "kept", 0) + 1
        QU += [dict(name=r["name"], result=k, measurements=c[k]) for k in sorted(c)]
    seen = [v for v in V if v["verdict"] != "no data yet"]
    pos = [v for v in V if v["kind"] == "positive"]; off = [v for v in seen if v["kind"] == "offset" and v.get("surveys")]; ev = [v for v in V if v["kind"] == "event"]
    expect_off = [r for r in T if r["kind"] == "offset" and r["query"] == "yes"]
    conf = sum(v["verdict"] == "confirmed" for v in off); test = [v for v in off if v["verdict"] == "refuted"]; lost = sum(v["verdict_with_flash"] == "refuted" for v in test)
    gate = []
    if any(v["verdict"] == "no data yet" for v in pos): gate.append("positive controls incomplete")
    if any(v["verdict"] not in ("no data yet", "confirmed") for v in pos): gate.append("a positive control was not found")
    if len(off) < len(expect_off): gate.append("offset positions incomplete")
    if conf > P["offset_max_confirmed"]: gate.append("too many offset positions with a detection")
    if test and lost / len(test) > P["injection_max_refuted_fraction"]: gate.append("artificial flashes are being refuted")
    if not P["point_photometry_can_refute"]:
        for v in ev: v["verdict"] = "dark at the listed point" if v["verdict"] == "refuted" else v["verdict"]
    for v in ev: v["controls"] = "; ".join(gate) or "ok"
    keys = "name kind verdict note controls missing surveys nights_total nights_in_core decisive_nights detections null_time_nights secondary_kn_decisive_nights brightest_detection_mag deepest_core_limit".split()
    save("verdicts.csv", [v for v in V if v["kind"] != "offset"], keys)
    save("controls.csv", [v for v in V if v["kind"] != "event"], ["name", "kind", "parent", "verdict", "verdict_with_flash"] + keys[3:4] + keys[5:])
    if NI: save("nights.csv", NI, list(NI[0]))
    if QU: save("quality.csv", QU, list(QU[0]))
    print("positive controls confirmed: %d of %d" % (sum(v["verdict"] == "confirmed" for v in pos), len(pos)))
    print("offset positions confirmed: %d of %d with data (allowed: %d)" % (conf, len(off), P["offset_max_confirmed"]))
    print("artificial flashes wrongly refuted: %d of %d testable offset positions" % (lost, len(test)))
    for k in ("confirmed", "variable source at the place", "unclear, inspect", "refuted", "dark at the listed point", "not testable", "no data yet"): print("events %-30s %d" % (k + ":", sum(v["verdict"] == k for v in ev)))
    if any(v.get("missing") and v["verdict"] != "no data yet" for v in ev): print("NOTE: some event verdicts rest on one of two services only, see the column 'missing'.")
    if any(v.get("surveys") for v in ev) and not P["frozen_on_points_and_atlas"]: print("WARNING: event data are present, but frozen_on_points_and_atlas is not set in prereg.json.")
    if gate: print("STOP, do not read the event verdicts yet: " + "; ".join(gate))
if __name__ == "__main__": main()

"""Searches the ZTF difference images for light anywhere within radius_arcsec of each event, by the rules of prereg.json.
Needs: numpy, astropy.   Run:  python search_images.py

Every image is turned into a map of point-source flux (its own point-spread function as the filter).  Every place of a
fine sky grid then has a light curve, and the rules of evaluate.py are applied to it: baseline for each reference image,
errors scaled to the scatter at that place, the same windows and thresholds.

Verdict for the area
  confirmed                     light in the detection window at one place, which is quiet otherwise
                                and it has the shape of a star (shape_min), unlike the remains of a badly subtracted star
  variable source in the area   light in the detection window only at places that also flash in the shifted windows
  unclear, inspect              a bright night in the core window that does not meet the rules for a detection
  refuted                       at least excluded_area_min of the area is excluded.  A place is excluded by a night in the core
                                window in which the expected light would stand out by expected_snr_min sigma, but less than
                                night_snr_min was measured.
  not testable                  none of these
  incomplete, load again        more than missing_images_max of the exposures are not loaded yet, or the area would be refuted while
                                an exposure of the detection window is missing.  Exposures that are unavailable (see gaps) do not
                                count as missing, but with one of them in the detection window the verdict is never "refuted"
The four offset fields around each place are searched in the same way and must stay empty.

Writes  area_verdicts.csv  events, positive controls and offset fields
        area_sources.csv   every place with a detection
        area_unavailable.csv  every exposure without an image, and whether it counts as missing or unavailable"""
import csv, datetime, math, os, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
import evaluate as ev, query_ztf_images as qi
P, A = ev.P, ev.P["area_search"]; H = ev.H
warnings.filterwarnings("ignore", message="All-NaN slice")            # places without data stay NaN on purpose

def rsd(x, axis=None):
    m = np.nanmedian(x, axis=axis, keepdims=True); return 1.4826 * np.nanmedian(np.abs(x - m), axis=axis)

def without_fill(d, hd):
    """Sets the parts of an image that hold no measurement to NaN.  Where the exposure and its reference image do not overlap,
    ZTF difference images are filled with a nearly constant number, often thousands below zero.  Such places show less
    scatter than the read-out noise of the camera alone, which real sky never does.  The rim of the filled part goes too."""
    n, rim = 5, 3; least = 0.5 * float(hd.get("READNOI", 9.0)) / float(hd.get("GAIN", 6.2)); q = np.pad(np.where(np.isfinite(d), d, 0.0), n, mode="edge")      # padded, so that narrow filled strips at the border are found too
    flat = np.lib.stride_tricks.sliding_window_view(q, (n, n)).std((2, 3)) < least      # one value for each box of n x n pixels, at its first corner
    H_, W_ = d.shape; bad = np.zeros((flat.shape[0] + n + 2 * rim, W_ + 2 * n + 2 * rim), bool); wide = bad.copy(); a, b = flat.shape
    for i in range(n + 2 * rim): bad[i:i + a, :b] |= flat                               # every pixel of a flat box, and rim pixels around it
    for j in range(n + 2 * rim): wide[:, j:] |= bad[:, :bad.shape[1] - j]
    return np.where(wide[n + rim:n + rim + H_, n + rim:n + rim + W_], np.nan, d)

def flux_map(d, psf):
    """Point-source flux and error at every pixel, in image units.  Pixels with too little usable area become NaN."""
    ok = np.isfinite(d); d = np.where(ok, d - np.nanmedian(d), 0.0); psf = np.nan_to_num(psf.astype(float)); psf = psf / psf.sum()
    s = tuple(a + b for a, b in zip(d.shape, psf.shape)); cy, cx = (n // 2 for n in psf.shape)
    def corr(a, k):                                   # correlation with the kernel centred on its middle pixel
        c = np.fft.irfft2(np.fft.rfft2(a, s) * np.conj(np.fft.rfft2(k, s)), s); return np.roll(c, (cy, cx), (0, 1))[:d.shape[0], :d.shape[1]]
    norm = corr(ok.astype(float), psf ** 2); full = (psf ** 2).sum(); use = norm >= A["psf_weight_min"] * full
    f = np.where(use, corr(d, psf) / np.where(use, norm, 1), np.nan); e = np.where(use, rsd(d[ok]) / np.sqrt(np.where(use, norm, 1)), np.nan)
    k = rsd(f[use] / e[use]) if use.any() else 1.0    # pixels are correlated: take the real scatter of the map
    return f, e * k

def sample(img, x, y):
    """Bilinear interpolation; NaN outside."""
    i, j = np.floor(x).astype(int), np.floor(y).astype(int); ok = (i >= 0) & (j >= 0) & (i < img.shape[1] - 1) & (j < img.shape[0] - 1); i, j = np.where(ok, i, 0), np.where(ok, j, 0); u, v = x - i, y - j
    r = (img[j, i] * (1 - u) + img[j, i + 1] * u) * (1 - v) + (img[j + 1, i] * (1 - u) + img[j + 1, i + 1] * u) * v
    return np.where(ok, r, np.nan)

def grid():
    n = int(A["radius_arcsec"] / A["grid_arcsec"]); a = np.arange(-n, n + 1) * A["grid_arcsec"]; x, y = np.meshgrid(a, a); k = np.hypot(x, y) <= A["radius_arcsec"]; return x[k], y[k]

def sky(ra, dec, dx, dy): return ra + dx / 3600 / math.cos(math.radians(dec)), dec + dy / 3600

def read(name, ra, dec, fields):
    """Light curves of every grid place.  Returns the exposures and, per field, flux and error arrays (exposure, place) in microjansky."""
    folder = os.path.join(qi.OUT, name); gx, gy = grid(); X = []; F = {k: [] for k in fields}; E = {k: [] for k in fields}
    with open(os.path.join(folder, "index.csv"), encoding="utf-8") as f: rows = [r for r in csv.DictReader(f) if r["state"] == "ok"]
    for r in rows:
        if int(float(r["infobits"])) >= A["infobits_max"]: continue
        with fits.open(os.path.join(folder, r["file"] + "_diff.fits")) as h: d, hd = np.array(h[0].data, float), h[0].header.copy()
        with fits.open(os.path.join(folder, r["file"] + "_psf.fits")) as h: psf = np.array(h[0].data, float)
        if "MAGZP" not in hd: sys.exit("%s: no zero point MAGZP in the header. Similar entries: %s" % (r["file"], [k for k in hd if "ZP" in k]))
        d = without_fill(d, hd)
        if np.isfinite(d).sum() < 1000: continue
        f, e = flux_map(d, psf); c = 10 ** (-0.4 * (float(hd["MAGZP"]) - ev.ZP)); w = WCS(hd)
        X.append(dict(file=r["file"], mjd=float(r["obsjd"]) - 2400000.5, filt=r["filtercode"][1:], ref="-".join((r["filtercode"], r["field"], r["ccdid"], r["qid"]))))
        for k, (ox, oy) in fields.items():
            x, y = w.all_world2pix(*sky(ra, dec, gx + ox, gy + oy), 0); F[k].append(sample(f, x, y) * c); E[k].append(sample(e, x, y) * c)
    return X, {k: (np.array(F[k]), np.array(E[k])) for k in fields}

def gaps(name, t0):
    """Exposures that query_ztf_images.py could not load.  One is unavailable, no longer missing, if it timed out at least
    unavailable_timeouts_min times, on unavailable_days_min dates (UTC) and over at least unavailable_hours_min hours.
    Refusals do not count.  Only the attempts decide, never the brightness."""
    folder = os.path.join(qi.OUT, name); log = os.path.join(folder, "attempts.csv"); tries = {}; out = []; read_t = lambda s: datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
    if os.path.exists(log):
        with open(log, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["kind"] == "hang": tries.setdefault(r["file"], []).append(read_t(r["time_utc"]))
    with open(os.path.join(folder, "index.csv"), encoding="utf-8") as f: rows = list(csv.DictReader(f))
    for r in rows:
        if r["state"] not in ("not loaded", "unreadable") and not r["state"].startswith("HTTP"): continue
        t = sorted(tries.get(r["file"], [])); never = r["state"] == "not loaded" and len(t) >= A["unavailable_timeouts_min"] and len({x.date() for x in t}) >= A["unavailable_days_min"] and (t[-1] - t[0]).total_seconds() >= 3600 * A["unavailable_hours_min"]
        day = float(r["obsjd"]) - 2400000.5 - t0; w = P["detection_window_days"]
        out.append(dict(name=name, file=r["file"], filtercode=r["filtercode"], days_from_peak="%.2f" % day, in_detection_window="yes" if w[0] <= day <= w[1] else "no", counts_as="unavailable" if never else "missing", timeouts=len(t), first_utc=str(t[0]) if t else "", last_utc=str(t[-1]) if t else ""))
    return out, len(rows)

def missing(name):
    """Share of the exposures that are still missing, without the unavailable ones."""
    G, n = gaps(name, 0.0); return sum(g["counts_as"] == "missing" for g in G) / max(n, 1)

def wmean(f, e):
    w = np.where(np.isfinite(f) & np.isfinite(e), 1 / e ** 2, 0.0); s = w.sum(0)
    with np.errstate(all="ignore"): return np.where(s > 0, (np.nan_to_num(f) * w).sum(0) / s, np.nan), np.where(s > 0, s ** -0.5, np.nan)

def group(X, idx):
    out = []
    for flt in sorted({X[i]["filt"] for i in idx}):
        g = []
        for i in sorted((i for i in idx if X[i]["filt"] == flt), key=lambda i: X[i]["mjd"]):
            if g and X[i]["mjd"] - X[g[-1]]["mjd"] > P["night_gap_days"]: out.append(g); g = []
            g.append(i)
        if g: out.append(g)
    return out

def nights(X, F, E, t0, quiet_until):
    """The rules of evaluate.calibrate and evaluate.night, for all places at once."""
    F = F.copy(); npl = F.shape[1]; S = np.ones_like(F); B = np.zeros_like(F); base = np.zeros(len(X), bool)
    with np.errstate(all="ignore"):
        for ref in {x["ref"] for x in X}:
            I = [i for i, x in enumerate(X) if x["ref"] == ref]; q = [i for i in I if ev.in_quiet(X[i]["mjd"] - t0, quiet_until)]
            if len(q) < P["baseline"]["min_exposures"]: continue
            n = np.isfinite(F[q]).sum(0); lev = np.nanmedian(F[q], 0); sc = np.fmax(1.0, rsd((F[q] - lev) / E[q], 0)); N = [wmean(F[g], E[g]) for g in group(X, q)]
            if len(N) >= 5: sc = np.fmax(sc, rsd(np.array([(f - lev) / e for f, e in N]), 0))
            eb = 1.2533 * sc * np.nanmedian(E[q], 0) / np.sqrt(np.maximum(n, 1)); few = n < P["baseline"]["min_exposures"]; base[I] = True
            F[I] = np.where(few, np.nan, F[I] - lev); S[I] = sc; B[I] = eb
        out = []
        for g in group(X, [i for i in range(len(X)) if base[i]]):
            f, e0 = wmean(F[g], E[g]); e = np.hypot(e0 * S[g].max(0), B[g].max(0)); r = F[g] / E[g]
            out.append(dict(idx=g, mjd=float(np.mean([X[i]["mjd"] for i in g])), filt=X[g[0]]["filt"], n=np.isfinite(F[g]).sum(0), f=f, e=e, snr=f / e, snr_raw=f / e0,
                            s=(r / S[g] >= P["single_snr_min"]).sum(0), s_raw=(r >= P["single_snr_min"]).sum(0)))
    return out, npl

def detected(N, npl, raw=False):
    """Best signal-to-noise of a detection at each place (0 = none), and the nights that belong to it."""
    multi = np.zeros(npl, bool); cnt = np.zeros(npl, int); hit = []
    for n in N:
        q, s = (n["snr_raw"], n["s_raw"]) if raw else (n["snr"], n["s"]); hi = q >= P["night_snr_min"]; k = P["single_exposures_min"]
        m, one = hi & (n["n"] >= k) & (s >= k), hi & (n["n"] < k); multi |= m; cnt += one; hit.append((m | one, q))
    det = multi | (cnt >= P["single_groups_confirm_min"]); best = np.zeros(npl)
    for h, q in hit: best = np.where(det & h, np.fmax(best, q), best)
    return best, [h & det for h, _ in hit]

def null_count(N, npl, t0, quiet_until):
    hits = []
    if quiet_until is not None:
        k = P["single_exposures_min"]; hits = [(n["mjd"], (n["snr_raw"] >= P["night_snr_min"]) & ((n["n"] < k) | (n["s_raw"] >= k))) for n in N if n["mjd"] - t0 <= quiet_until]
    else:
        for s in P["null_time_shifts_days"]:
            W = ev.window(N, t0 + s, P["detection_window_days"]); hits += [(n["mjd"], h) for n, h in zip(W, detected(W, npl, True)[1])]
    total = np.zeros(npl, int); cur = None; last = None
    for t, h in sorted(hits, key=lambda x: x[0]):
        if last is None or t - last > 0.4:
            if cur is not None: total += cur
            cur = np.zeros(npl, bool)
        cur = cur | h; last = t
    return total + cur if cur is not None else total

def excluded(N, npl, t0, T, add=False):
    """Places where a night of the core window rules out the expected light.  add=True puts that light in first."""
    out = np.zeros(npl, bool); m = P["colour_margin_mag"]
    for n in ev.window(N, t0, P["core_window_days"]):
        if n["filt"] not in m: continue
        need = ev.flux(T + P["expected_fade_in_core_mag"] + m[n["filt"]]); q = n["snr"] + (need / n["e"] if add else 0)
        out |= (need >= A["expected_snr_min"] * n["e"]) & (q < P["night_snr_min"]) & (q > -P["night_snr_min"])
    return out

def why(X, N, t0, T, quiet_until=None):
    """Plain numbers that explain a verdict; they change nothing."""
    q = {}; m = P["colour_margin_mag"]
    for x in X: q.setdefault(x["ref"], [0, 0, 0]); q[x["ref"]][0] += 1; q[x["ref"]][1] += ev.in_quiet(x["mjd"] - t0, quiet_until); q[x["ref"]][2] += len(ev.window([x], t0, P["detection_window_days"]))
    good = {r for r, v in q.items() if v[1] >= P["baseline"]["min_exposures"]}; deep = [float(np.nanmedian(ev.flux(T + P["expected_fade_in_core_mag"] + m[n["filt"]]) / n["e"])) for n in ev.window(N, t0, P["core_window_days"]) if n["filt"] in m and np.isfinite(n["e"]).any()]
    seen = lambda w: 100 * float(np.mean(np.any([np.isfinite(n["f"]) for n in ev.window(N, t0, w)], 0))) if ev.window(N, t0, w) else 0.0
    return "reference images with a baseline %d of %d; exposures in the detection window %d, with a baseline %d; in the core window %d; expected light in the best core night %s sigma (needed %.0f); part of the area with usable data: %.0f %% in the detection window, %.0f %% in the core window" % (
        len(good), len(q), sum(v[2] for v in q.values()), sum(q[r][2] for r in good), len(ev.window(X, t0, P["core_window_days"])), "%.1f" % max(deep) if deep else "-", A["expected_snr_min"], seen(P["detection_window_days"]), seen(P["core_window_days"])), q

def likeness(name, files, ra, dec):
    """How much the light at a place looks like a star: 1 = exactly the point-spread function, 0 = not at all.
    The badly subtracted remains of a bright star are light and dark next to each other and score low.  The noise is
    taken out, so that faint real light is not punished for it."""
    folder = os.path.join(qi.OUT, name); good = rest = 0.0; h = 3
    for n in files:
        with fits.open(os.path.join(folder, n + "_diff.fits")) as q: d, hd = np.array(q[0].data, float), q[0].header.copy()
        with fits.open(os.path.join(folder, n + "_psf.fits")) as q: psf = np.nan_to_num(np.array(q[0].data, float)); psf /= psf.sum()
        d = without_fill(d, hd); x, y = (float(v) for v in WCS(hd).all_world2pix(ra, dec, 0)); i, j = int(round(x)), int(round(y))
        if not (h <= i < d.shape[1] - h and h <= j < d.shape[0] - h): continue
        a = d[j - h:j + h + 1, i - h:i + h + 1] - np.nanmedian(d); ok = np.isfinite(a); s2 = rsd(d[np.isfinite(d)]) ** 2
        if ok.sum() < 40 or not s2 > 0: continue
        v, u = np.mgrid[-h:h + 1, -h:h + 1].astype(float); cy, cx = (k // 2 for k in psf.shape); best = None
        for ex in (-0.5, 0.0, 0.5):                          # the grid is coarse: allow half a pixel of play
            for ey in (-0.5, 0.0, 0.5):
                k = sample(psf, cx + u - (x - i) - ex, cy + v - (y - j) - ey)[ok]; amp = (a[ok] * k).sum() / (k * k).sum(); r = ((a[ok] - amp * k) ** 2).sum()
                if best is None or r < best[0]: best = (r, amp * abs(amp) * (k * k).sum())
        good += best[1] / s2; rest += best[0] / s2 - (ok.sum() - 1)
    return math.sqrt(max(good, 0.0) / (max(good, 0.0) + max(rest, 0.0))) if good > 0 else 0.0

def judge(X, F, E, t0, T, quiet_until=None, shape=None):
    """shape(files, dx, dy) gives the likeness of the light of a night to a star; without it every source passes."""
    gx, gy = grid(); npl = len(gx)
    if not X: return dict(verdict="not testable", sources=[], area=0.0, false=0.0, core=0, why="no exposures", refs={})
    N, _ = nights(X, F, E, t0, quiet_until); core = ev.window(N, t0, P["core_window_days"]); W = ev.window(N, t0, P["detection_window_days"]); best, hits = detected(W, npl); nul = null_count(N, npl, t0, quiet_until); src = []; left = best.copy()
    while left.max() > 0:
        i = int(left.argmax()); src.append(dict(dx=gx[i], dy=gy[i], snr=best[i], null=int(nul[i]), quiet=nul[i] <= P["null_time_max_nights_clean"])); n = max((n for n, h in zip(W, hits) if h[i]), key=lambda n: n["snr"][i]); src[-1]["shape"] = shape([X[k]["file"] for k in n["idx"]], gx[i], gy[i]) if shape else 1.0; left[np.hypot(gx - gx[i], gy - gy[i]) <= A["source_separation_arcsec"]] = 0
    ex = excluded(N, npl, t0, T); wrong = excluded(N, npl, t0, T, True); bright = any((n["snr"] >= P["night_snr_min"]).any() for n in core)
    real = [s for s in src if s["shape"] >= A["shape_min"]]                  # the others are remains of stars
    v = ("confirmed" if any(s["quiet"] for s in real) else "variable source in the area" if real else "unclear, inspect" if bright else "refuted" if ex.mean() >= A["excluded_area_min"] else "not testable")
    text, refs = why(X, N, t0, T, quiet_until)
    return dict(verdict=v, why=text, refs=refs, sources=src, area=float(ex.mean()), false=float(wrong[ex].mean()) if ex.any() else 0.0, core=len(core))

def main():
    with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f: T = {r["name"]: r for r in csv.DictReader(f)}
    ctl = {c["name"]: c for c in P["positive_controls"]}; d = P["null_offset_arcsec"]; V = []; Q = []; lack = []; GAP = []
    for name, kind, ra, dec, _, _ in qi.centres():
        if not os.path.exists(os.path.join(qi.OUT, name, "index.csv")): lack.append((name, kind)); continue
        fields = {"": (0, 0), "_offN": (0, d), "_offE": (d, 0), "_offS": (0, -d), "_offW": (-d, 0)}; gone = missing(name); t0 = float(T[name]["peak_mjd"]); G, _ = gaps(name, t0); GAP += G; hole = {g["counts_as"] for g in G if g["in_detection_window"] == "yes"}; Tm = float(T[name]["T_peak"]); X, D = read(name, ra, dec, fields); c = ctl.get(name)
        for k, (F, E) in D.items():
            J = judge(X, F, E, t0, Tm, c["quiet_until_days"] if c and not k else None, lambda files, dx, dy: likeness(name, files, *sky(ra, dec, dx + fields[k][0], dy + fields[k][1]))); v = J["verdict"]; note = ""
            if c and not k:
                px, py = (c["ra_published"] - ra) * 3600 * math.cos(math.radians(dec)), (c["dec_published"] - dec) * 3600; near = [math.hypot(s["dx"] - px, s["dy"] - py) for s in J["sources"] if s["quiet"] and s["shape"] >= A["shape_min"]]
                note = "nearest source %.1f arcsec from the published place" % min(near) if near else "no source"
                if v == "confirmed" and min(near) > A["control_match_arcsec"]: v = "light at a wrong place"
            if v == "refuted" and hole:                                     # light could hide in an exposure that nobody has seen
                v = "incomplete, load again" if "missing" in hole else "not testable"; note = "would be refuted, but exposures in the detection window could not be loaded"
            if gone > A["missing_images_max"]: v = "incomplete, load again"
            V.append(dict(name=name + k, kind="offset" if k else kind, verdict=v, exposures=len(X), nights_in_core=J["core"], area_excluded="%.3f" % J["area"], flash_wrongly_excluded="%.3f" % J["false"], sources=len(J["sources"]), note=note, why=J["why"]))
            if not k: detail = J["refs"]
            Q += [dict(name=name + k, verdict="remains of a star" if s["shape"] < A["shape_min"] else "quiet otherwise" if s["quiet"] else "variable", shape="%.2f" % s["shape"], offset_east_arcsec="%.1f" % s["dx"], offset_north_arcsec="%.1f" % s["dy"], ra_deg="%.5f" % sky(ra, dec, s["dx"] + fields[k][0], 0)[0], dec_deg="%.5f" % sky(ra, dec, 0, s["dy"] + fields[k][1])[1], snr="%.1f" % s["snr"], null_time_nights=s["null"]) for s in J["sources"]]
        print(name, V[-5]["verdict"], "area excluded", V[-5]["area_excluded"], V[-5]["note"]); print("   ", V[-5]["why"])
        if G: print("    exposures without an image: %d missing, %d unavailable (%d of them in the detection window)" % (sum(g["counts_as"] == "missing" for g in G), sum(g["counts_as"] == "unavailable" for g in G), sum(g["in_detection_window"] == "yes" for g in G)))
        for r, n in sorted(detail.items()): print("      %-16s exposures %3d, quiet %3d, in the detection window %2d" % (r, *n), flush=True)
    pos = [v for v in V if v["kind"] == "positive"]; off = [v for v in V if v["kind"] == "offset"]; evs = [v for v in V if v["kind"] == "event"]; gate = []
    if any(k == "positive" for _, k in lack) or not pos: gate.append("positive controls incomplete")
    if any(v["verdict"].startswith("incomplete") for v in pos + off): gate.append("images of controls incomplete")
    if any(v["verdict"] != "confirmed" and not v["verdict"].startswith("incomplete") for v in pos): gate.append("a positive control was not found")
    if sum(v["verdict"] == "confirmed" for v in off) > P["offset_max_confirmed"]: gate.append("too many offset fields with a detection")
    if any(float(v["flash_wrongly_excluded"]) > P["injection_max_refuted_fraction"] for v in off): gate.append("artificial flashes are being excluded")
    for v in evs: v["controls"] = "; ".join(gate) or "ok"
    ev.save("area_verdicts.csv", V, ["name", "kind", "verdict", "note", "controls", "exposures", "nights_in_core", "area_excluded", "flash_wrongly_excluded", "sources", "why"])
    ev.save("area_sources.csv", Q, ["name", "verdict", "offset_east_arcsec", "offset_north_arcsec", "ra_deg", "dec_deg", "snr", "shape", "null_time_nights"])
    ev.save("area_unavailable.csv", GAP, ["name", "file", "filtercode", "days_from_peak", "in_detection_window", "counts_as", "timeouts", "first_utc", "last_utc"])
    print("positive controls confirmed: %d of %d" % (sum(v["verdict"] == "confirmed" for v in pos), len(pos)))
    print("offset fields confirmed: %d of %d (allowed: %d)" % (sum(v["verdict"] == "confirmed" for v in off), len(off), P["offset_max_confirmed"]))
    for k in ("confirmed", "variable source in the area", "unclear, inspect", "refuted", "not testable", "incomplete, load again"): print("events %-30s %d" % (k + ":", sum(v["verdict"] == k for v in evs)))
    if lack: print("no images yet: " + ", ".join(n for n, _ in lack))
    if evs and not P["frozen_on"]: print("WARNING: event data are present, but frozen_on is not set in prereg.json.")
    if gate: print("STOP, do not read the event verdicts yet: " + "; ".join(gate))
if __name__ == "__main__": main()

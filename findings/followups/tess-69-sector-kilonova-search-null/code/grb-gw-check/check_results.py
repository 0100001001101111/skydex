"""Recomputes the numbers of the follow-up from the attached tables.  Standard library only.
Run from the repository root:  python3 findings/followups/tess-69-sector-kilonova-search-null/code/grb-gw-check/check_results.py"""
import bisect, collections, csv, hashlib, math, os, re
H = os.path.dirname(os.path.abspath(__file__))
def rows(n):
    with open(os.path.join(H, n), encoding="utf-8") as f: return list(csv.DictReader(f))
with open(os.path.join(H, "FROZEN.txt"), encoding="utf-8") as f: lines = re.findall(r"^([0-9a-f]{64})  (\S+)$", f.read(), re.M)
for s, n in lines:
    with open(os.path.join(H, n), "rb") as f: assert hashlib.sha256(f.read()).hexdigest() == s, n
print("files unchanged since the rules were fixed: %d" % len(lines))
STRUCK = {"J0312-1030", "J1153+4327", "J2103-3926"}
E = {r["name"]: (float(r["peak_btjd"]) + 56999.5, 10.0 if r["shape"] == "slower" else 5.0) for r in rows("open_events.csv") if r["name"] not in STRUCK}
RUNS = [(58574, 58757), (58788, 58935), (60088, 60326), (60410, 60703), (60703, 60998)]
W, M = rows("in_window.csv"), rows("position_matches.csv"); print("events: %d" % len(E)); mu = {}
for k in ("gbm_short", "gbm_localised", "swift", "gw_neutron_star", "gbm_long", "gw_other"):
    total = 0.0
    for e, (t, pre) in E.items():
        lo, hi = 57966, 61390
        if k.startswith("gw"):
            run = [r for r in RUNS if r[0] <= t <= r[1]]
            if not run: continue
            lo, hi = run[0]
        T = sorted(float(r["mjd"]) for r in M if r["event"] == e and r["list"] == k)
        S = [10 * s for s in range(-500, 501) if abs(s) >= 2 and t - pre + 10 * s >= lo and t + 0.5 + 10 * s <= hi]
        if S: total += sum(bisect.bisect_right(T, t + 0.5 + s) - bisect.bisect_left(T, t - pre + s) for s in S) / len(S)
    q = [r for r in W if r["list"] == k]; hit = [r for r in q if r["inside_90pct"] == "yes"]; mu[k] = total
    print("%-16s in the windows %3d (%d different), place fits %d, expected by chance %.3f  %s" % (k, len(q), len({r["trigger"] for r in q}), len(hit), total, "; ".join("%s %s %s d" % (r["event"], r["trigger"], r["days_from_peak"]) for r in hit)))
tail = lambda n, m: 1 - math.exp(-m) * sum(m ** i / math.factorial(i) for i in range(n))
print("long bursts: chance of 3 or more %.1f %%, of 4 or more %.1f %%" % (100 * tail(3, mu["gbm_long"]), 100 * tail(4, mu["gbm_long"])))
v = [float(r["share_of_window_visible_to_fermi_gbm"]) for r in rows("fermi_visibility.csv")]; print("Fermi saw the place for %.0f to %.0f %% of the window, mean %.0f %%" % (100 * min(v), 100 * max(v), 100 * sum(v) / len(v)))
a = rows("weak_alerts.csv"); p = [float(r["p_bns_plus_nsbh"]) for r in a if r["p_bns_plus_nsbh"]]; print("weak alerts in the windows: %d, with a classification %d, highest neutron-star probability %.3f" % (len(a), len(p), max(p)))
print("events with the peak in a gravitational-wave observing run: %d (one of them, J1250-1429, in its break from 1 April to 11 June 2025)" % sum(any(a <= t <= b for a, b in RUNS) for t, _ in E.values()))

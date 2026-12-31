"""Recomputes the numbers of the follow-up from the attached tables and the parent's limits.json.  Standard library only.
Run from the repository root:  python3 findings/followups/tess-69-sector-kilonova-search-null/code/atlas-open-events/check_results.py"""
import collections, csv, hashlib, json, math, os, re
H = os.path.dirname(os.path.abspath(__file__)); PARENT = os.path.join(H, "..", "..", "..", "..", "code", "tess-69-sector-kilonova-search-null", "limits.json")
def rows(n):
    with open(os.path.join(H, n), encoding="utf-8") as f: return list(csv.DictReader(f))
def upper(n, cl=0.9):
    a, b = 0.0, 60.0
    for _ in range(100):
        m = (a + b) / 2; p = math.exp(-m) * sum(m ** k / math.factorial(k) for k in range(n + 1)); a, b = (m, b) if p > 1 - cl else (a, m)
    return a
with open(os.path.join(H, "FROZEN.txt"), encoding="utf-8") as f: lines = re.findall(r"^([0-9a-f]{64})  (\S+)$", f.read(), re.M)
for s, n in lines:
    with open(os.path.join(H, n), "rb") as f: assert hashlib.sha256(f.read()).hexdigest() == s, n
print("frozen files unchanged: %d" % len(lines))
V, W = rows("event_verdicts.csv"), rows("frozen_run_verdicts.csv"); print("events:", dict(collections.Counter(r["verdict"] for r in V if r["kind"] == "event")), " controls:", dict(collections.Counter(r["verdict"] for r in V if r["kind"] == "positive")))
print("events in the frozen run, before the correction:", dict(collections.Counter(r["verdict"] for r in W if r["kind"] == "event")))
a, b = {r["name"]: r for r in V}, {r["name"]: r for r in W}; print("verdicts changed by the correction:", ", ".join(n for n in a if a[n]["verdict"] != b[n]["verdict"] and "_off" not in n), "; area changed:", sum(a[n]["area_excluded"] != b[n]["area_excluded"] for n in a))
G = [r for r in rows("frozen_run_skipped.csv")]; print("images without a reference date: %d, in the detection window: %d" % (len(G), sum(r["in_detection_window"] == "yes" for r in G)))
off = [r for r in V if r["kind"] == "offset"]; share = lambda r: float(re.search(r"usable data: (\d+) %", r["why"]).group(1)) if "usable data" in r["why"] else 0.0
print("offset fields: %d, with data for more than half of the area in the detection window: %d, with a find: %s" % (len(off), sum(share(r) > 50 for r in off), ", ".join(r["name"] for r in off if r["verdict"] == "confirmed")))
print("offset fields of J2103-3926:", ", ".join("%s %s" % (r["name"][-1], r["verdict"]) for r in off if r["name"].startswith("J2103")))
with open(PARENT, encoding="utf-8") as f: L = json.load(f)
v = L["volume"]["limit_per_gpc3_yr"]["90"]["f"]; p = L["per_area"]["galaxy 17.5-18.5"]["limit_per_deg2_yr"]["90"]["f"]
for text, k in (("J1153+4327, J0312-1030 and J2103-3926 struck", 3), ("one of the two with a weak galaxy core stays open", 2), ("both of them stay open", 1)): print("%s: N = %d, %.0f per Gpc3 and year; T 17.5 to 18.5 near galaxies N = %d, %.4f per square degree and year" % (text, 10 - k, v * upper(10 - k) / upper(10), 8 - k, p * upper(8 - k) / upper(8)))
M = [tuple(float(x) for x in r.values()) for r in rows("core_map_J2103-3926.csv")]
print("J2103-3926: %.1f %% of the area excluded, highest measured %.1f sigma" % (100 * sum(e >= 8 and abs(m) < 5 for _, _, e, m in M) / len(M), max(m for *_, m in M)))
for r in (3, 5, 12): q = [(e, m) for x, y, e, m in M if math.hypot(x, y) <= r]; print("  within %2d arcsec of the galaxy core: %d of %d places excluded, expected %.1f to %.1f sigma, measured at most %.1f" % (r, sum(e >= 8 and abs(m) < 5 for e, m in q), len(q), min(e for e, _ in q), max(e for e, _ in q), max(m for _, m in q)))

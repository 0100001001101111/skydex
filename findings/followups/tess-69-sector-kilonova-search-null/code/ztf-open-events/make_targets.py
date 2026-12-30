"""Builds targets.csv (events, positive controls, offset controls) from open_events.csv and prereg.json.
Standard library only.  Run:  python make_targets.py"""
import csv, json, math, os
H = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(H, "prereg.json"), encoding="utf-8"))
BTJD0 = 2457000.0            # BTJD = BJD - 2457000
def mjd(btjd): return btjd + BTJD0 - 2400000.5
rows = []
def add(name, kind, ra, dec, btjd, T, parent="", surveys=("atlas", "ztf")):
    t = mjd(float(btjd)); a, b = P["query_window_days"]
    rows.append(dict(name=name, kind=kind, parent=parent, ra_deg="%.5f" % ra, dec_deg="%.5f" % dec,
                     peak_mjd="%.3f" % t, mjd_min="%.3f" % (t + a), mjd_max="%.3f" % (t + b), T_peak=T,
                     query="no" if (parent or name) in P["declared_not_testable"] or "atlas" not in surveys else "yes",
                     ztf="yes" if "ztf" in surveys and dec >= P["ztf_min_dec_deg"] and (parent or name) not in P["declared_not_testable"] else "no"))
for c in P["positive_controls"]:
    add(c["name"], "positive", c["ra_published"], c["dec_published"], c["peak_btjd"], c["T_peak"], surveys=c.get("surveys", ("atlas", "ztf")))
off = P["null_offset_arcsec"] / 3600.0
for r in csv.DictReader(open(os.path.join(H, "open_events.csv"), encoding="utf-8")):
    ra, dec = float(r["ra_deg"]), float(r["dec_deg"])
    add(r["name"], "event", ra, dec, r["peak_btjd"], r["T_peak_listed"])
    cd = math.cos(math.radians(dec))
    for tag, dra, ddec in (("N", 0, off), ("E", off / cd, 0), ("S", 0, -off), ("W", -off / cd, 0)):
        add(r["name"] + "_off" + tag, "offset", (ra + dra) % 360.0, dec + ddec, r["peak_btjd"], r["T_peak_listed"], r["name"])
with open(os.path.join(H, "targets.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
n = lambda k: sum(r["kind"] == k for r in rows)
print("declared not testable, no requests: %d events" % sum(r["query"] == "no" and r["kind"] == "event" for r in rows))
print("targets.csv: %d events, %d positive controls, %d offset controls; %d ZTF requests" % (n("event"), n("positive"), n("offset"), sum(r["ztf"] == "yes" for r in rows)))

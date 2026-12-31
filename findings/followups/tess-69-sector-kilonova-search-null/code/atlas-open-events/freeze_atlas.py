"""Freezes the rules of the ATLAS image search.  Run once:  python3 freeze_atlas.py
Refuses if a control is not confirmed or if data of an event are already present.  Sets frozen_on in prereg.json, writes the
checksums of all files to FROZEN.txt and collects the files for the commit in the folder freeze/ next to this script."""
import csv, datetime, glob, hashlib, json, os, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); PATH = ("findings", "followups", "tess-69-sector-kilonova-search-null", "code", "atlas-open-events")
FILES = ["LIESMICH.md", "prereg.json", "open_events.csv", "targets.csv", "query_atlas_images.py", "convert_atlas.py", "search_atlas.py", "search_images.py", "query_ztf_images.py", "evaluate.py", "test_atlas.py", "freeze_atlas.py"]
RESULT = {"area_verdicts.csv": "controls_verdicts.csv", "area_sources.csv": "controls_sources.csv", "nights.csv": "controls_nights.csv"}

def table(name):
    with open(os.path.join(H, name), encoding="utf-8") as f: return list(csv.DictReader(f))

def main():
    lack = [n for n in FILES + list(RESULT) if not os.path.exists(os.path.join(H, n))]
    if lack: sys.exit("Nothing was changed. Missing files: " + ", ".join(lack))
    p = os.path.join(H, "prereg.json")
    with open(p, encoding="utf-8") as f: text = f.read()
    P = json.loads(text)
    if P["frozen_on"]: sys.exit("Already frozen on %s. Nothing was changed." % P["frozen_on"])
    V = table("area_verdicts.csv"); pos = [r for r in V if r["kind"] == "positive"]; off = sum(r["kind"] == "offset" and r["verdict"] == "confirmed" for r in V); T = table("targets.csv")
    want = {r["name"] for r in T if r["kind"] == "positive"}; good = {r["name"] for r in pos if r["verdict"] == "confirmed"}
    if want != good or off > P["offset_max_confirmed"]: sys.exit("Nothing was changed. The controls are not in order: %d of %d confirmed, %d offset fields with a find." % (len(good & want), len(want), off))
    seen = [r["name"] for r in T if r["kind"] == "event" and (glob.glob(os.path.join(H, "data", "*", r["name"] + "*")) or os.path.exists(os.path.join(H, r["name"])))]
    if seen: sys.exit("Nothing was changed. Data of events are already present: " + ", ".join(seen))
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"); new = text.replace('"frozen_on": null', '"frozen_on": "%s"' % now, 1)
    if json.loads(new)["frozen_on"] != now: sys.exit("Nothing was changed. frozen_on was not found in prereg.json.")
    with open(p, "w", encoding="utf-8") as f: f.write(new)
    out = os.path.join(H, "freeze", *PATH); shutil.rmtree(os.path.join(H, "freeze"), ignore_errors=True); os.makedirs(out)
    for n in FILES: shutil.copy(os.path.join(H, n), out)
    for a, b in RESULT.items(): shutil.copy(os.path.join(H, a), os.path.join(out, b))
    lines = []
    for n in sorted(os.listdir(out)):
        with open(os.path.join(out, n), "rb") as f: lines.append("%s  %s" % (hashlib.sha256(f.read()).hexdigest(), n))
    s = "Frozen on %s: rules of the ATLAS image search, before any image of an event was loaded.\nControls: %d of %d confirmed, %d of %d offset fields with a find.\n\nSHA-256\n%s\n" % (now, len(good), len(want), off, sum(r["kind"] == "offset" for r in V), "\n".join(lines))
    for d in (H, out):
        with open(os.path.join(d, "FROZEN.txt"), "w", encoding="utf-8") as f: f.write(s)
    print("Frozen on %s. Controls: %d of %d confirmed." % (now, len(good), len(want))); print("For the commit, upload the folder: " + os.path.join(H, "freeze", "findings"))
if __name__ == "__main__": main()

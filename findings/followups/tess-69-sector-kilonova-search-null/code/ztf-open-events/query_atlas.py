"""Requests ATLAS forced photometry (difference images) for every row of targets.csv with query=yes.
Needs: pip install requests.

Access: set the environment variable ATLAS_TOKEN to your API token.  Without it the script asks
for your ATLAS user name and password in the terminal (nothing is stored or printed).

Run:  python query_atlas.py              (all targets; finished ones are skipped)
      python query_atlas.py positive     (only one kind: positive | event | offset)

Files in data/atlas, one per target:
  <name>.txt      light curve
  <name>.empty    the service answered, but there are no measurements  (counts as "not testable")
  <name>.failed   the service reported an error, text inside           (asked again on the next run)
  <name>.pending  task address, still queued after an hour             (picked up again on the next run)

NOTE: written from the service's published API description and not yet tested against it."""
import csv, getpass, json, os, sys, time
import requests
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "data", "atlas")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prereg.json"), encoding="utf-8") as _f: P = json.load(_f)
BASE = "https://fallingstar-data.com/forcedphot"
POLL_S, POLL_MAX_S, BAD_MAX = 10, 3600, 20

def token():
    t = os.environ.get("ATLAS_TOKEN")
    if t: return t
    r = requests.post(BASE + "/api-token-auth/", data={"username": input("ATLAS user name: "), "password": getpass.getpass("ATLAS password: ")}, timeout=60)
    if r.status_code != 200: sys.exit("ATLAS login failed: HTTP %d" % r.status_code)
    return r.json()["token"]

def call(method, url, head, **kw):
    """One request.  Waits and repeats on throttling (429), server errors and dropped connections."""
    for _ in range(BAD_MAX):
        try: r = requests.request(method, url, headers=head, timeout=120, **kw)
        except requests.RequestException as e: print("  connection problem (%s), waiting" % type(e).__name__); time.sleep(POLL_S); continue
        if r.status_code != 429 and r.status_code < 500: return r
        wait = r.headers.get("Retry-After", "")
        wait = int(wait) if wait.isdigit() else POLL_S
        print("  HTTP %d, waiting %d s" % (r.status_code, wait)); time.sleep(wait)
    sys.exit("The service failed %d times in a row. Stopped; run the script again later." % BAD_MAX)

def write(path, text):
    """Writes through a temporary file, so an interrupted run leaves no half file behind."""
    with open(path + ".part", "w", encoding="utf-8") as f: f.write(text)
    os.replace(path + ".part", path)

def is_light_curve(text):
    first = text.lstrip().split("\n", 1)[0]
    return first.startswith("###") and "uJy" in first and "duJy" in first

def drop(path):
    if os.path.exists(path): os.remove(path)

def one(r, head):
    base = os.path.join(OUT, r["name"])
    if os.path.exists(base + ".txt") or os.path.exists(base + ".empty"): return "have"
    task = open(base + ".pending", encoding="utf-8").read().strip() if os.path.exists(base + ".pending") else None
    if not task:
        q = call("POST", BASE + "/queue/", head, data={"ra": r["ra_deg"], "dec": r["dec_deg"], "mjd_min": r["mjd_min"], "mjd_max": r["mjd_max"], "send_email": False})
        if q.status_code != 201: sys.exit("%s: HTTP %d %s" % (r["name"], q.status_code, q.text[:200]))
        task = q.json()["url"]; write(base + ".pending", task)
    start = time.time()
    while True:
        a = call("GET", task, head)
        if a.status_code == 404: drop(base + ".pending"); return "task no longer known, run again"
        if a.status_code != 200: sys.exit("%s: HTTP %d while waiting" % (r["name"], a.status_code))
        j = a.json()
        if j.get("finishtimestamp"): break
        if time.time() - start > POLL_MAX_S: return "still queued, run again later"
        time.sleep(POLL_S)
    if j.get("error_msg") or not j.get("result_url"):
        write(base + ".failed", str(j.get("error_msg") or "finished without a result address")); drop(base + ".pending")
        return "FAILED: %s" % j.get("error_msg")
    a = call("GET", j["result_url"], head)
    if a.status_code != 200 or not is_light_curve(a.text):
        write(base + ".failed", "HTTP %d, not a light curve: %s" % (a.status_code, a.text[:300])); return "FAILED: the result is not a light curve"
    rows = [x for x in a.text.splitlines() if x.strip() and not x.startswith("#")]
    write(base + (".txt" if rows else ".empty"), a.text); drop(base + ".pending"); drop(base + ".failed")
    return "saved, %d measurements" % len(rows) if rows else "no measurements"

def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["query"] == "yes" and (not only or r["kind"] == only)]
    if not P["frozen_on_points_and_atlas"] and any(r["kind"] != "positive" for r in rows):
        rows = [r for r in rows if r["kind"] == "positive"]; print("Events are locked until frozen_on_points_and_atlas is set in prereg.json. Only the controls are asked.")
    head = {"Authorization": "Token " + token(), "Accept": "application/json"}
    for r in rows: print(r["name"], one(r, head), flush=True)
if __name__ == "__main__": main()

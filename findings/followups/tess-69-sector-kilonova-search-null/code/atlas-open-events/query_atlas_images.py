"""Asks the ATLAS forced photometry server for the measurements and the difference images of every event in targets.csv.
Needs: pip install requests numpy astropy, and an account at https://fallingstar-data.com/forcedphot/

Run:  python3 query_atlas_images.py          (events only; the images of the two controls were loaded by hand)
It asks for your ATLAS user name and password (or reads ATLAS_TOKEN).  Neither is stored or shown.
Events are locked until frozen_on is set in prereg.json.

One event after the other: measurement, image request, download, unpacking into <event>/job<number>/.  The run can be stopped with
Ctrl-C and started again; it goes on where it was (state.json).  The server keeps at most 5 image requests for each
account.  After an image file is safely unpacked the script deletes its own image request there, never any other.
The server delivers at most images_per_request_max images; if there are more measurements, the script says so and the
missing ones count as missing in the search."""
import csv, getpass, glob, json, os, re, shutil, sys, time, zipfile
import requests
import evaluate as ev
P, H = ev.P, ev.H; BASE = "https://fallingstar-data.com/forcedphot"; STATE = os.path.join(H, "state.json")
POLL_S, BAD_MAX, UNPACK_MAX = 20, 20, 3_000_000_000; sleep = time.sleep

def token():
    t = os.environ.get("ATLAS_TOKEN")
    if t: return t
    r = requests.post(BASE + "/api-token-auth/", data={"username": input("ATLAS user name: "), "password": getpass.getpass("ATLAS password (not shown while typing): ")}, timeout=60)
    if r.status_code != 200: sys.exit("ATLAS login failed: HTTP %d. Please check user name and password." % r.status_code)
    return r.json()["token"]

def call(method, url, head, **kw):
    """One request.  Waits and repeats on throttling, server errors and dropped connections."""
    for _ in range(BAD_MAX):
        try: r = requests.request(method, url, headers=head, timeout=120, allow_redirects=False, **kw)
        except requests.RequestException as e: print("  connection problem (%s), waiting" % type(e).__name__, flush=True); sleep(POLL_S); continue
        if r.status_code < 500 and not (r.status_code == 429 and r.headers.get("Retry-After")): return r
        w = r.headers.get("Retry-After", ""); w = min(int(w), 900) if w.isdigit() else POLL_S; print("  HTTP %d, waiting %d s" % (r.status_code, w), flush=True); sleep(w)
    sys.exit("The server failed %d times in a row. Nothing is lost; run the script again later." % BAD_MAX)

def load():
    if not os.path.exists(STATE): return {}
    with open(STATE, encoding="utf-8") as f: return json.load(f)
def save(S):
    with open(STATE + ".part", "w", encoding="utf-8") as f: json.dump(S, f, indent=1)
    os.replace(STATE + ".part", STATE)

def wait(task, head, what):
    """The finished task, or None if the server does not know it any more."""
    start = time.time(); shown = 0
    while True:
        r = call("GET", "%s/queue/%d/" % (BASE, task), head)
        if r.status_code == 404: return None
        if r.status_code != 200: sys.exit("HTTP %d while waiting for %s" % (r.status_code, what))
        j = r.json()
        if j.get("finishtimestamp"): return j
        if time.time() - start > shown: print("  waiting for %s, %d min so far, place in the queue: %s" % (what, (time.time() - start) / 60, j.get("queuepos")), flush=True); shown += 300
        sleep(POLL_S)

def download(url, path, head):
    for _ in range(BAD_MAX):
        try:
            with requests.get(url, headers=head, stream=True, timeout=120) as r:
                if r.status_code != 200: raise requests.RequestException("HTTP %d" % r.status_code)
                with open(path + ".part", "wb") as f:
                    for b in r.iter_content(1 << 20): f.write(b)
            if zipfile.is_zipfile(path + ".part"): os.replace(path + ".part", path); return
            print("  the image file is damaged, loading it again", flush=True)
        except requests.RequestException as e: print("  download interrupted (%s), trying again" % e, flush=True)
        sleep(POLL_S)
    sys.exit("The image file could not be loaded. Run the script again later.")

def unpack(path, dst):
    """Only plain files with harmless names, all into one folder."""
    os.makedirs(dst, exist_ok=True); n = 0
    with zipfile.ZipFile(path) as z:
        if sum(i.file_size for i in z.infolist()) > UNPACK_MAX: sys.exit("%s would unpack to more than 3 GB. Stopped." % path)
        for i in z.infolist():
            b = os.path.basename(i.filename)
            if i.is_dir() or not re.fullmatch(r"[\w.-]+\.(fits|txt)", b): continue
            with z.open(i) as a, open(os.path.join(dst, b), "wb") as f: shutil.copyfileobj(a, f)
            n += b.endswith("_diff.fits")
    return n

def one(r, S, head):
    name = r["name"]; s = S.setdefault(name, {})
    if s.get("done"): return "is here (%d images)" % s["images"]
    for _ in range(3):
        if not s.get("measurement"):
            q = call("POST", BASE + "/queue/", head, data={"ra": r["ra_deg"], "dec": r["dec_deg"], "mjd_min": r["mjd_min"], "mjd_max": r["mjd_max"], "send_email": False})
            if q.status_code != 201: sys.exit("%s: HTTP %d %s" % (name, q.status_code, q.text[:300]))
            s["measurement"] = q.json()["id"]; save(S)
        j = wait(s["measurement"], head, "the measurement of " + name)
        if j is None: s.clear(); continue
        if j.get("error_msg"): return "FAILED: %s" % j["error_msg"]
        folder = os.path.join(H, name, "job%d" % s["measurement"])
        if not glob.glob(os.path.join(folder, "job*.txt")):
            t = call("GET", j["result_url"], head)
            if t.status_code != 200 or not t.text.startswith("###MJD"): return "FAILED: the result is not a light curve (HTTP %d)" % t.status_code
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "job%d.txt" % s["measurement"]), "w", encoding="utf-8") as f: f.write(t.text)
            s["rows"] = sum(bool(l.strip()) and l[0] != "#" for l in t.text.splitlines()); save(S); print("  %d exposures" % s["rows"], flush=True)
        if not s["rows"]: s.update(done=True, images=0); save(S); return "no exposures"
        if s["rows"] > P["atlas_images"]["images_per_request_max"]: print("  more exposures than the server delivers as images; the rest will count as missing", flush=True)
        if not s.get("images_task"):
            q = call("POST", "%s/queue/%d/requestimages/" % (BASE, s["measurement"]), head); m = re.search(r"newids=(\d+)", q.headers.get("Location", ""))
            if q.status_code == 302 and m: s["images_task"] = int(m.group(1)); s["own"] = True
            elif q.status_code == 409: 
                k = call("GET", "%s/queue/%d/" % (BASE, s["measurement"]), head).json().get("imagerequest_task_id")
                if not k: sys.exit("%s: an image request exists, but the server does not name it." % name)
                s["images_task"] = k
            elif q.status_code == 429: sys.exit("The server holds 5 image requests of yours already. Please delete finished ones in your ATLAS list (their images must be on your computer), then start this script again.")
            elif q.status_code == 404: s.clear(); save(S); continue
            else: sys.exit("%s: image request refused, HTTP %d %s" % (name, q.status_code, q.text[:300]))
            save(S)
        j = wait(s["images_task"], head, "the images of " + name)
        if j is None: s.pop("images_task"); save(S); continue
        if j.get("error_msg") or not j.get("result_imagezip_url"): return "FAILED: %s" % (j.get("error_msg") or "the server gave no image file")
        z = os.path.join(H, name, "images.zip"); print("  loading the images", flush=True); download(j["result_imagezip_url"], z, head); s["images"] = unpack(z, folder); s["done"] = True; save(S); os.remove(z)
        if s.get("own"): call("DELETE", "%s/queue/%d/" % (BASE, s["images_task"]), head)
        return "loaded, %d images for %d exposures" % (s["images"], s["rows"])
    return "FAILED: the server lost the request several times"

def main():
    if not P["frozen_on"]: sys.exit("Events are locked until frozen_on is set in prereg.json. Nothing was asked.")
    with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f: R = [r for r in csv.DictReader(f) if r["kind"] == "event"]
    head = {"Authorization": "Token " + token(), "Accept": "application/json"}; S = load(); bad = []
    for k, r in enumerate(R):
        print("%s (%d of %d)" % (r["name"], k + 1, len(R)), flush=True); m = one(r, S, head); print("  " + m, flush=True)
        if m.startswith("FAILED"): bad.append(r["name"])
    print("Not finished: %s. Please send this output." % ", ".join(bad) if bad else "All images are here. Next: python3 search_atlas.py")
if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: sys.exit("Stopped. Run the script again to go on.")

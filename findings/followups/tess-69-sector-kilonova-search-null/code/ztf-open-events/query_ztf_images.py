"""Loads ZTF difference-image cutouts from the public IRSA archive.  No account is needed for public data.
Needs: pip install requests numpy astropy

Run:  python query_ztf_images.py             (all; finished images are skipped)
      python query_ztf_images.py positive    (only the positive controls)      or: event

One cutout covers the listed place and the four offset fields around it.  Files in data/ztf_images/<name>:
  index.csv            one line per exposure in the time window, with the state of its download
  <exposure>_diff.fits  difference image    <exposure>_psf.fits  its point-spread function

Positive controls are centred on the place listed by the TESS search, not on the published one, because the
test is whether the search finds them from there.

Images already loaded are used again, also those from the first version of this script.  The run can be stopped with
Ctrl-C and started again at any time.  To save time and traffic the script asks for a cutout first.  If the archive does
not cut compressed files, it reads only the needed part of the file (about 1 MB), and only if that fails the whole file.
There is only one request at a time, with a pause after each.  If the archive refuses a request, the script waits, longer
each time, and stops when it keeps refusing.  Every failed attempt is noted with its reason in attempts.csv."""
import collections, csv, email.utils, io, json, math, os, sys, time
import numpy as np, requests
from astropy.io import fits
from astropy.wcs import WCS
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "data", "ztf_images")
SEARCH = "https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci"; DATA = "https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci"
NEED = ("field", "ccdid", "qid", "filtercode", "imgtypecode", "obsjd", "filefracday", "infobits")
BLOCK = 1 << 18; PAUSE_MIN, PAUSE_MAX = 1.0, 8.0         # seconds between two requests: longer after a failure, shorter again after a success
PATIENCE = (30, 30)                                      # seconds to wait for an image, for its first and second attempt in one run
REFUSED_WAIT = (60, 120, 240, 480, 900)                  # seconds to wait after refusals in a row; one more refusal ends the run
HANG_PROBE, PROBE_REST = 6, (0, 120, 300)                # after so many timeouts in a row ask for an image that came before; seconds to wait before each try
with open(os.path.join(H, "prereg.json"), encoding="utf-8") as _f: P = json.load(_f)

class Unavailable(Exception):
    """No usable answer.  kind: "hang" (waited in vain) or "refused" (the archive said no at once)."""
    def __init__(self, kind="hang", reason="timeout", wait=0): super().__init__(reason); self.kind, self.reason, self.wait = kind, reason, wait
class Stop(Exception): pass
class Hangs(Stop): pass                                  # ends one place; twice in a row ends the run
SESSION = {}; WAIT = {"read": 90}; HOW = {"cutout": 0, "part": 0}      # HOW: number of failures of each way to load an image
PACE = {"s": PAUSE_MIN}; sleep = time.sleep

def retry_after(v):
    """Seconds from a Retry-After header: a number or a date."""
    if not v: return 0
    try: return max(0, int(v))
    except ValueError:
        try: return max(0, email.utils.parsedate_to_datetime(v).timestamp() - time.time())
        except (TypeError, ValueError): return 0

def get(url, **kw):
    """One request without repetition, followed by the pause.  Raises Unavailable with the exact reason."""
    if "s" not in SESSION: SESSION["s"] = requests.Session()
    t = time.time()
    try: r = SESSION["s"].get(url, timeout=(10, WAIT["read"]), **kw)
    except requests.RequestException as e:
        SESSION.clear(); hang = isinstance(e, requests.Timeout) or time.time() - t > 0.8 * WAIT["read"]; c = e
        while getattr(c, "__cause__", None) or getattr(c, "__context__", None): c = c.__cause__ or c.__context__      # the innermost reason
        raise Unavailable("hang" if hang else "refused", "timeout" if hang else "%s (%s)" % (type(e).__name__, str(c)[:80]))
    if r.status_code == 429 or r.status_code >= 502:
        v = r.headers.get("Retry-After"); raise Unavailable("refused", "HTTP %d%s" % (r.status_code, ", Retry-After %s" % v if v else ""), retry_after(v))
    sleep(PACE["s"]); return r

def patient(f, *a):
    """For the short search request: several attempts."""
    for pause in (5, 30, 120, None):
        try: return f(*a)
        except Unavailable as e:
            if pause is None: raise
            pause = max(pause, e.wait); print("  the archive search does not answer (%s), trying again in %d s" % (e.reason, pause), flush=True); sleep(pause)

def centres():
    """name, kind, ra, dec, mjd_min, mjd_max for every place that ZTF can see and that is not declared untestable."""
    listed = {c["name"]: (c["ra_deg"], c["dec_deg"]) for c in P["positive_controls"]}; out = []
    with open(os.path.join(H, "targets.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["ztf"] == "yes" and r["kind"] != "offset":
                ra, dec = listed.get(r["name"], (float(r["ra_deg"]), float(r["dec_deg"]))); out.append((r["name"], r["kind"], ra, dec, float(r["mjd_min"]), float(r["mjd_max"])))
    return out

def exposures(ra, dec, a, b):
    r = get(SEARCH, params={"POS": "%.5f,%.5f" % (ra, dec), "WHERE": "obsjd>%.3f AND obsjd<%.3f" % (a + 2400000.5, b + 2400000.5), "ct": "csv"})
    rows = list(csv.DictReader(io.StringIO(r.text)))
    if r.status_code != 200 or (rows and any(k not in rows[0] for k in NEED)) or (not rows and "obsjd" not in r.text):
        sys.exit("Unexpected answer from the archive search: HTTP %d %s" % (r.status_code, r.text[:300]))
    return rows

def with_earlier(M, a, t0, quiet_until):
    """Exposures of the query window, plus older ones for the baseline.  Chosen by date only, never by brightness.
    A reference image that has exposures in the detection window but fewer than min_exposures quiet ones gets the latest
    older exposures, until earlier_exposures_target quiet ones are there."""
    B = P["baseline"]; lo, hi = P["detection_window_days"]; late = B["quiet_days"][0] if quiet_until is None else quiet_until; early = B["quiet_days"][1] if quiet_until is None else 1e9
    day = lambda m: float(m["obsjd"]) - 2400000.5 - t0; ref = lambda m: tuple(int(m[k]) if k != "filtercode" else m[k] for k in ("filtercode", "field", "ccdid", "qid")); usable = lambda m: int(float(m["infobits"])) < P["area_search"]["infobits_max"]
    main_ = [m for m in M if day(m) + t0 > a]; add = []
    for r in sorted({ref(m) for m in main_ if lo <= day(m) <= hi}):
        n = sum(usable(m) and (day(m) <= late or day(m) >= early) for m in main_ if ref(m) == r)
        if n >= B["min_exposures"]: continue
        old = sorted((m for m in M if ref(m) == r and day(m) + t0 <= a and day(m) <= late and usable(m)), key=day, reverse=True)[:B["earlier_exposures_target"] - n]; add += old
        print("  baseline of %s-%d-%d-%d: %d quiet exposures, %d older ones added" % (*r, n, len(old)), flush=True)
    return main_ + add

def address(m):
    t = m["filefracday"]
    return "%s/%s/%s/%s/ztf_%s_%06d_%s_c%02d_%s_q%d" % (DATA, t[:4], t[4:8], t[8:], t, int(m["field"]), m["filtercode"], int(m["ccdid"]), m["imgtypecode"], int(m["qid"]))

class Remote(io.RawIOBase):
    """A file in the archive, read in blocks on demand."""
    def __init__(self, url): self.url, self.pos, self.blocks, self.size = url, 0, {}, None; self.block(0)
    def block(self, i):
        if i not in self.blocks:
            r = get(self.url, headers={"Range": "bytes=%d-%d" % (i * BLOCK, (i + 1) * BLOCK - 1)}); self.status = r.status_code
            if r.status_code == 200 and i == 0:                  # the archive ignored the range and sent everything
                self.size = len(r.content); self.blocks = {k: r.content[k * BLOCK:(k + 1) * BLOCK] for k in range((self.size - 1) // BLOCK + 1)}; HOW["part"] += 1
            elif r.status_code == 206: self.blocks[i] = r.content; self.size = int(r.headers["Content-Range"].rsplit("/", 1)[1])
            else: raise OSError("HTTP %d" % r.status_code)
        return self.blocks[i]
    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos
    def seek(self, o, whence=0): self.pos = o if whence == 0 else (self.pos if whence == 1 else self.size) + o; return self.pos
    def read(self, n=-1):
        n = max(0, self.size - self.pos if n is None or n < 0 else min(n, self.size - self.pos))
        if not n: return b""
        d = b"".join(self.block(i) for i in range(self.pos // BLOCK, (self.pos + n - 1) // BLOCK + 1)); o = self.pos % BLOCK; self.pos += n; return d[o:o + n]

def plane(f, ra=None, dec=None):
    """First two-dimensional image of a FITS file, compressed or not.  From a large image only the part around ra, dec."""
    size = P["area_search"]["cutout_arcsec"]
    with fits.open(f, memmap=False) as h:
        for x in h:
            if x.header.get("NAXIS", 0) != 2 or not hasattr(x, "section"): continue
            hd = x.header.copy(); ny, nx = x.shape
            if ra is None or max(ny, nx) <= 1.5 * size: return np.array(x.data, dtype="float32"), hd
            w = WCS(hd); px, py = w.all_world2pix(ra, dec, 0); n = size / (3600 * math.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))) / 2
            x0, x1, y0, y1 = (int(v) for v in (max(0, px - n), min(nx, px + n + 1), max(0, py - n), min(ny, py + n + 1)))
            if x1 - x0 < 30 or y1 - y0 < 30: raise LookupError("place not on the image")
            hd["CRPIX1"] -= x0; hd["CRPIX2"] -= y0; return np.array(x.section[y0:y1, x0:x1], dtype="float32"), hd
    raise ValueError("no image in the file")

def save(path, data, header):
    fits.PrimaryHDU(data, header).writeto(path + ".part", overwrite=True); os.replace(path + ".part", path)

def cutout(ra, dec): return {"center": "%.5f,%.5f" % (ra, dec), "size": "%darcsec" % P["area_search"]["cutout_arcsec"], "gzip": "false"}

def loaded_elsewhere():
    """Images that came for other places."""
    out = []
    for name, _, ra, dec, _, _ in centres():
        p = os.path.join(OUT, name, "index.csv")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f: out += [(r, ra, dec) for r in csv.DictReader(f) if r["state"] == "ok"]
    return out

FILE_STATES = {401: "not public", 403: "not public", 404: "no difference image"}
def difference(url, ra, dec):
    """State, image, header.  Remembers which way of loading works."""
    if HOW["cutout"] < 2:
        r = get(url, params=cutout(ra, dec))
        if r.status_code in FILE_STATES: return FILE_STATES[r.status_code], None, None
        if r.status_code == 200:
            try: return ("ok",) + plane(io.BytesIO(r.content), ra, dec)
            except LookupError: return "place not on the image", None, None
            except (OSError, ValueError, TypeError): pass
        HOW["cutout"] += 1
    if HOW["part"] < 2:
        try: return ("ok",) + plane(Remote(url), ra, dec)
        except LookupError: return "place not on the image", None, None
        except (OSError, ValueError, TypeError, KeyError): HOW["part"] += 1
    r = get(url)
    if r.status_code in FILE_STATES: return FILE_STATES[r.status_code], None, None
    if r.status_code != 200: return "HTTP %d" % r.status_code, None, None
    try: return ("ok",) + plane(io.BytesIO(r.content), ra, dec)
    except LookupError: return "place not on the image", None, None
    except (OSError, ValueError, TypeError): return "unreadable", None, None

def load(m, ra, dec, folder):
    """State of one exposure.  Raises Unavailable if the archive gave no usable answer."""
    base = address(m); name = os.path.join(folder, base.rsplit("/", 1)[1])
    if os.path.exists(name + "_diff.fits") and os.path.exists(name + "_psf.fits"): return "ok"
    if int(float(m["infobits"])) >= P["area_search"]["infobits_max"]: return "bad quality"
    if not os.path.exists(name + "_diff.fits"):
        state, d, h = difference(base + "_scimrefdiffimg.fits.fz", ra, dec)
        if state != "ok": return state
        save(name + "_diff.fits", d, h)
    q = get(base + "_diffimgpsf.fits")
    if q.status_code != 200: return "no point-spread function"
    try: pd, ph = plane(io.BytesIO(q.content))
    except (OSError, ValueError, TypeError): return "unreadable"
    save(name + "_psf.fits", pd, ph); return "ok"

def fetch(name, ra, dec, a, b, t0=None, quiet_until=None):
    """All exposures of one place, one after the other.  An image that fails goes to the end of the list.
    Writes index.csv in any case, also after Ctrl-C.  Returns the number of images that are still missing; Stop ends the whole run."""
    folder = os.path.join(OUT, name); os.makedirs(folder, exist_ok=True); WAIT["read"] = 90; PACE["s"] = PAUSE_MIN; log = os.path.join(folder, "attempts.csv")
    M = patient(exposures, ra, dec, a, b) if t0 is None else with_earlier(patient(exposures, ra, dec, a - P["baseline"]["earlier_days_max"], b), a, t0, quiet_until)
    S = ["not loaded"] * len(M); files = [address(m).rsplit("/", 1)[1] for m in M]; asked = [0] * len(M); before = collections.Counter(); why = collections.Counter(); start = time.time(); got = refused = hang = probes = 0
    if os.path.exists(log):
        with open(log, encoding="utf-8") as f: before.update(r["file"] for r in csv.DictReader(f))
    def there(i): return all(os.path.exists(os.path.join(folder, files[i] + e)) for e in ("_diff.fits", "_psf.fits"))
    pending = []
    def note(kind):
        """Writes the timeouts since the last answer.  "hang" only if the archive did deliver another image afterwards;
        "outage" or "unproven" otherwise, because then nothing is known about the image itself."""
        for n, t, k, w in pending: record(n, t, kind if k == "hang" else k, w)
        pending.clear()
    def record(*row):
        new = not os.path.exists(log)
        with open(log, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if new: w.writerow(["file", "time_utc", "kind", "reason"])
            w.writerow(row)
    def alive():
        """Does an image that came before still come?  Then only the asked images hang, not the archive.  None: there is none to ask."""
        nonlocal probes
        known = [(M[i], ra, dec) for i in range(len(M)) if S[i] == "ok"] or loaded_elsewhere()
        if not known: return None
        for rest in PROBE_REST:
            sleep(rest); WAIT["read"] = PATIENCE[0]; m, r, d = known[probes * 7 % len(known)]; probes += 1             # another one each time
            try:
                if get(address(m) + "_scimrefdiffimg.fits.fz", params=cutout(r, d)).status_code == 200: return True
            except Unavailable as e:
                if e.kind == "refused": raise Stop("The archive refuses requests (%s)." % e.reason)
        return False
    try:
        todo = collections.deque(sorted((i for i in range(len(M)) if not there(i)), key=lambda i: before[files[i]])); total = len(todo)      # images that failed in earlier runs come last
        print("  %s: %d of %d images are here, %d to do, one at a time" % (name, len(M) - total, len(M), total), flush=True)
        for i in range(len(M)):
            if there(i): S[i] = "ok"
        while todo:
            i = todo.popleft(); WAIT["read"] = PATIENCE[asked[i]]
            try:
                S[i] = load(M[i], ra, dec, folder); got += 1
                if S[i] != "bad quality": refused = hang = 0; note("hang"); PACE["s"] = max(PAUSE_MIN, PACE["s"] / 2)      # bad quality is known without a request
                if got % 10 == 0: print("  %s %d of %d done, %.0f s" % (name, got, total, time.time() - start), flush=True)
            except Unavailable as e:
                asked[i] += 1; why[e.reason] += 1; PACE["s"] = min(PAUSE_MAX, PACE["s"] * 2); pending.append((files[i], time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), e.kind, e.reason))
                if asked[i] < len(PATIENCE): todo.append(i)
                if e.kind == "refused":
                    refused += 1
                    if refused > len(REFUSED_WAIT): raise Stop("The archive keeps refusing requests (%s)." % e.reason)
                    pause = max(REFUSED_WAIT[refused - 1], e.wait); print("  refused: %s. Waiting %d s" % (e.reason, pause), flush=True); sleep(pause)
                else:
                    hang += 1; print("  no answer within %d s, image put back" % WAIT["read"], flush=True)
                    if hang % HANG_PROBE: sleep(PACE["s"]); continue
                    a = alive()
                    if a is None and hang < 3 * HANG_PROBE: sleep(PROBE_REST[1]); continue
                    if not a: note("outage"); raise Hangs("No image comes at the moment, not even a known one.")
                    note("hang"); print("  a known image still comes, so only these images hang. Going on (%d done, %d left)" % (got, len(todo)), flush=True)
        if any(k == "hang" for _, _, k, _ in pending): note("hang" if alive() else "outage")
    finally:
        note("unproven")
        with open(os.path.join(folder, "index.csv.part"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(NEED) + ["file", "state"]); w.writeheader(); w.writerows(dict({k: m[k] for k in NEED}, file=n, state=s) for m, n, s in zip(M, files, S))
        os.replace(os.path.join(folder, "index.csv.part"), os.path.join(folder, "index.csv"))
        print(name, "exposures: %d in %.0f s," % (len(M), time.time() - start), ", ".join("%s %d" % (k, S.count(k)) for k in sorted(set(S))), flush=True)
        if why: print("  failed attempts:", ", ".join("%s: %d" % x for x in why.most_common()), flush=True)
    return S.count("not loaded")

def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None; open_ = 0; stuck = 0; late = []; locked = 0
    quiet = {c["name"]: c["quiet_until_days"] for c in P["positive_controls"]}
    for name, kind, ra, dec, a, b in centres():
        if only and kind != only: continue
        if kind == "event" and not P["frozen_on"]: locked += 1; continue
        try: open_ += fetch(name, ra, dec, a, b, (a + b) / 2, quiet.get(name)); stuck = 0
        except Unavailable as e: sys.exit("The archive search does not answer (%s). Run the script again later. Nothing is lost." % e.reason)
        except Hangs as e:
            stuck += 1; late.append(name); print("  %s: %s Going on with the next place." % (name, e), flush=True)
            if stuck == 2: sys.exit("Two places in a row hang. Please wait a few hours and start the same command again. Nothing is lost.")
        except Stop as e: sys.exit("%s Please wait a few hours and start the same command again. Nothing is lost." % e)
    print("way of loading:", "cutouts" if HOW["cutout"] < 2 else "parts of files" if HOW["part"] < 2 else "whole files")
    if locked: print("%d events are locked until frozen_on is set in prereg.json. They were not asked." % locked)
    if late: print("Not finished: %s. Start the same command again later." % ", ".join(late)); return
    print("%d images are still missing. Start the same command again later; it asks only for these." % open_ if open_ else "All images are here.")
if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: sys.exit("Stopped. Run the script again to continue; loaded images are kept.")

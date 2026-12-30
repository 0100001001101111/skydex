"""Short test: is the ZTF archive slow, or the own internet connection?   Run:  python3 test_connection.py
At most 8 small requests, one after the other.  It changes no file.  Do not run it while a download is running."""
import csv, glob, os, time
import requests
import query_ztf_images as qi
OTHER = "https://ipac-irsa-ztf.s3.us-east-1.amazonaws.com/ztf/enhanced/dr24/lc/hats/ztf_dr24_lc-hats/dataset/Norder=5/Dir=0/Npix=10/part0.snappy.parquet"
WAIT = 45

def ask(label, url, **kw):
    """Prints and returns (arrived, seconds until the first byte, megabytes per second)."""
    t = time.time(); first = None; size = 0
    try:
        with requests.get(url, timeout=(10, WAIT), stream=True, **kw) as r:
            for part in r.iter_content(1 << 16):
                first = first or time.time() - t; size += len(part)
                if time.time() - t > 2 * WAIT: break
        ok = r.status_code in (200, 206); s = time.time() - t
        print("  %-44s HTTP %d, first byte after %5.1f s, %7.0f KB in %5.1f s" % (label, r.status_code, first or s, size / 1e3, s), flush=True)
        return ok, first or s, size / 1e6 / max(s - (first or s), 0.01)
    except requests.RequestException as e:
        print("  %-44s no answer (%s) after %.0f s" % (label, type(e).__name__, time.time() - t), flush=True); return False, None, 0

def main():
    place = {c[0]: c[2:4] for c in qi.centres()}; have = None; lack = []
    for path in sorted(glob.glob(os.path.join(qi.OUT, "*", "index.csv"))):
        name = os.path.basename(os.path.dirname(path))
        with open(path, encoding="utf-8") as f: rows = list(csv.DictReader(f))
        have = have or next(((name, r) for r in rows if r["state"] == "ok"), None); lack += [(name, r) for r in rows if r["state"] == "not loaded"]
    if not have: raise SystemExit("No image has been loaded yet, so there is nothing to compare with.")
    def cut(x):
        ra, dec = place[x[0]]; return dict(url=qi.address(x[1]) + "_scimrefdiffimg.fits.fz", params={"center": "%.5f,%.5f" % (ra, dec), "size": "%darcsec" % qi.P["area_search"]["cutout_arcsec"], "gzip": "false"})
    print("Another server:"); line = ask("5 MB from the Amazon cloud", OTHER, headers={"Range": "bytes=0-4999999"})
    print("ZTF archive:"); ra, dec = place[have[0]]; search = ask("search request", qi.SEARCH, params={"POS": "%.5f,%.5f" % (ra, dec), "ct": "csv", "WHERE": "obsjd>2458840 AND obsjd<2458843"})
    old = ask("image that was loaded before", **cut(have)); n = len(lack); pick = [lack[i] for i in sorted({0, n // 3, 2 * n // 3, n - 1})] if n else []
    new = [ask("missing image %d of %d" % (lack.index(x) + 1, n), **cut(x)) for x in pick]; bad = next((x for x, a in zip(pick, new) if not a[0]), None)
    raw = ask("start of the file of a missing image", cut(bad)["url"], headers={"Range": "bytes=0-9999"}) if bad else None
    print("\nResult:")
    if not line[0] or line[2] < 0.3: print("  The own connection is slow or disturbed (%.1f MB/s from another server)." % line[2])
    elif not any(a[0] for a in [search, old] + new): print("  The own connection is fine (%.1f MB/s), but the archive does not answer at all: a fault there, or it blocks this connection." % line[2])
    elif not any(a[0] for a in [old] + new): print("  The own connection is fine (%.1f MB/s) and the search answers, but no images come, not even a known one: the image service is overloaded, or it slows this connection down." % line[2])
    elif not all(a[0] for a in [old] + new): print("  The own connection and the image service work in part: %d of %d tested images do not come%s." % (sum(not a[0] for a in [old] + new), len(new) + 1, ": cutting them out hangs, the files themselves can be read" if raw and raw[0] else ""))
    else: print("  Everything works now (%.1f MB/s from another server). Start the download again." % line[2])
if __name__ == "__main__": main()

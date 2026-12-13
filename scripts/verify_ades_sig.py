#!/usr/bin/env python3
"""
Verify Rubin Observatory X-ADES-SIG:v1 signatures embedded in ADES PSV files.

Implements the X-ADES-SIG v1 specification (https://github.com/juriclab/ades-sign/blob/main/SPEC.md):
  1. Offline cryptographic verification against a trusted keylist (`scripts/rubin_keys.json`),
     supporting Ed25519 (and ML-DSA-65 / composite when `ades-sign` or `cryptography>=47` is available).
  2. Optional online verification via Rubin's official `/verify-discovery/api/verify` endpoint
     when a key is not yet in the local keylist and a GitHub token is available.

Usage:
    python3 scripts/verify_ades_sig.py path/to/file.signed.psv [--keys scripts/rubin_keys.json] [--online]
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import ssl
import subprocess
import sys
import urllib.error
import urllib.request
import uuid
from typing import Any

PREFIX = b"! line X-ADES-SIG:"
CHUNK = 76
CONTEXT = b"X-ADES-SIG:v1"
DOMAIN = b"CompositeAlgorithmSignatures2025"
LABEL = b"COMPSIG-MLDSA65-Ed25519-SHA512"
WIDTH = 100
REQUIRED_CLAIMS = ("sarc-rules-passed", "detections-in-db")
RUBIN_VERIFY_URL = os.environ.get(
    "RUBIN_VERIFY_URL",
    "https://usdf-rsp-dev.slac.stanford.edu/verify-discovery/api/verify",
)
DEFAULT_KEYS_PATH = pathlib.Path(__file__).resolve().with_name("rubin_keys.json")

LINE_RE = re.compile(
    rb"([1-9][0-9]{0,3}):(?:key:([0-9a-f]{64})|alg:([a-z0-9-]{1,40})|([0-9]{3}):([A-Za-z0-9+/=]{1,76})"
    rb"|a:([a-z][a-z0-9-]{0,39}):([!-~](?:[ -~]*[!-~])?))"
)
TIME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
TOKEN_RE = r"[A-Za-z0-9._-]+"
CLAIMS_RE = re.compile(rf"^{TOKEN_RE}( {TOKEN_RE})*$")
AFTER = {"alg": {"key"}, "a": {"alg", "a"}, "chunk": {"alg", "a", "chunk"}}
OPENS_COMMENT_RE = re.compile(rb"^[ \t]*#[ \t]+comment[ \t\r]*\n?$")


class MalformedAdesSig(ValueError):
    pass


def has_ades_sig(data: bytes) -> bool:
    """Fast check for whether a PSV byte buffer contains an X-ADES-SIG block."""
    return PREFIX in data


def _split_lines(data: bytes) -> list[bytes]:
    return [line + b"\n" for line in data[:-1].split(b"\n")]


def _comment_start(lines: list[bytes]) -> int:
    for i, line in enumerate(lines):
        if OPENS_COMMENT_RE.fullmatch(line):
            return i
    raise MalformedAdesSig("header has no '# comment' block")


def _comment_end(lines: list[bytes]) -> int:
    end = _comment_start(lines) + 1
    while end < len(lines) and lines[end].startswith(b"!"):
        end += 1
    return end


def _decode_chunks(n: int, chunks: list[bytes]) -> bytes:
    if not chunks:
        raise MalformedAdesSig(f"signature {n}: no signature lines")
    if any(len(c) != CHUNK for c in chunks[:-1]):
        raise MalformedAdesSig(f"signature {n}: non-final chunks must be {CHUNK} base64 chars")
    raw_b64 = b"".join(chunks)
    try:
        sig = base64.b64decode(raw_b64, validate=True)
    except ValueError:
        sig = None
    if sig is None or base64.b64encode(sig) != raw_b64:
        raise MalformedAdesSig(f"signature {n}: not canonical base64")
    return sig


def parse_ades_sig(data: bytes) -> dict[str, Any]:
    """Parse X-ADES-SIG:v1 block from PSV bytes per SPEC.md."""
    if not data.endswith(b"\n"):
        raise MalformedAdesSig("file does not end with a line feed")
    if b"\x00" in data:
        raise MalformedAdesSig("file contains a NUL byte")

    lines = _split_lines(data)
    at = [i for i, line in enumerate(lines) if line.startswith(PREFIX)]
    if not at:
        return {"has_sig": False, "digest": None, "signatures": [], "comments": []}

    block_start, block_stop = at[0], at[-1] + 1
    if at != list(range(block_start, block_stop)):
        raise MalformedAdesSig("X-ADES-SIG lines are not one contiguous block")
    if block_stop != _comment_end(lines) or lines[block_start] != PREFIX + b"v1\n":
        raise MalformedAdesSig(
            "X-ADES-SIG block must start with X-ADES-SIG:v1 at the end of the first '# comment' block"
        )

    sigs: dict[int, list[Any]] = {}
    last_n: int | None = None
    for line in lines[block_start + 1 : block_stop]:
        body = line[len(PREFIX) : -1]
        m = LINE_RE.fullmatch(body)
        if not m:
            raise MalformedAdesSig(f"invalid X-ADES-SIG line: {line.decode('ascii', 'backslashreplace').strip()}")
        n = int(m[1])
        fp, alg, chunk_idx, chunk, attr_name, attr_val = m[2], m[3], m[4], m[5], m[6], m[7]
        if fp:
            if n in sigs:
                raise MalformedAdesSig(f"signature {n} appears twice")
            sigs[n] = [fp.decode("ascii"), None, [], [], "key"]
            last_n = n
            continue

        kind = "alg" if alg else "a" if attr_name else "chunk"
        if n != last_n or sigs[n][4] not in AFTER[kind]:
            raise MalformedAdesSig(f"signature {n}: line out of place")
        sigs[n][4] = kind

        if alg:
            sigs[n][1] = alg.decode("ascii")
        elif attr_name:
            name_s = attr_name.decode("ascii")
            val_s = attr_val.decode("ascii")
            if len(b"X-ADES-SIG:" + body) > WIDTH:
                raise MalformedAdesSig(f"signature {n}: attribute line exceeds {WIDTH} chars")
            if name_s != "claims" and any(k == name_s for k, _ in sigs[n][2]):
                raise MalformedAdesSig(f"signature {n}: attribute {name_s} appears twice")
            if name_s == "time":
                if not TIME_RE.fullmatch(val_s):
                    raise MalformedAdesSig(f"signature {n}: invalid time {val_s}")
                try:
                    dt.datetime.fromisoformat(val_s.replace("Z", "+00:00"))
                except ValueError as exc:
                    raise MalformedAdesSig(f"signature {n}: invalid time {val_s}") from exc
            if name_s == "claims" and not CLAIMS_RE.fullmatch(val_s):
                raise MalformedAdesSig(f"signature {n}: invalid claims {val_s}")
            sigs[n][2].append((name_s, val_s))
        else:
            sigs[n][3].append(chunk)
            if int(chunk_idx) != len(sigs[n][3]):
                raise MalformedAdesSig(f"signature {n}: chunk numbers out of order")

    signed_message = b"".join(line for line in lines if not line.startswith(PREFIX))
    file_digest = hashlib.sha512(signed_message).digest()
    comments = [
        line[:-1].decode("utf-8", "backslashreplace")
        for line in lines[_comment_start(lines) + 1 : block_start]
    ]

    parsed_sigs = []
    for n, (fp_s, alg_s, attrs, chunks, _) in sorted(sigs.items()):
        sig_bytes = _decode_chunks(n, chunks)
        claims = [tok for k, v in attrs if k == "claims" for tok in v.split()]
        sig_time = next((v for k, v in attrs if k == "time"), None)
        attr_bytes = b"".join(PREFIX + f"a:{k}:{v}\n".encode("ascii") for k, v in attrs)
        sig_digest = hashlib.sha512(signed_message + attr_bytes).digest()
        parsed_sigs.append(
            {
                "number": n,
                "fingerprint": fp_s,
                "alg": alg_s,
                "attrs": attrs,
                "claims": claims,
                "time": sig_time,
                "sig_bytes": sig_bytes,
                "sig_digest": sig_digest,
            }
        )

    return {
        "has_sig": True,
        "digest": file_digest.hex(),
        "signed_message": signed_message,
        "signatures": parsed_sigs,
        "comments": comments,
    }


def extract_psv_metadata(data: bytes) -> dict[str, Any]:
    """Extract distinct trkSub identifiers and whether the file is a TNO batch."""
    trk_subs: list[str] = []
    seen: set[str] = set()
    is_tno = False
    header_cols: list[str] | None = None
    trk_idx = 0
    for raw in data.decode("utf-8", "replace").splitlines():
        if raw.startswith("! line ") and "this file: TNO linkages" in raw:
            is_tno = True
            continue
        if raw.startswith("#") or raw.startswith("!") or not raw.strip():
            continue
        if header_cols is None:
            header_cols = [c.strip() for c in raw.split("|")]
            if "trkSub" in header_cols:
                trk_idx = header_cols.index("trkSub")
            continue
        parts = raw.split("|")
        if trk_idx < len(parts):
            t = parts[trk_idx].strip()
            if t and t not in seen:
                seen.add(t)
                trk_subs.append(t)
    return {"trkSubs": trk_subs, "tno": is_tno}


def _pem_to_der(pem_text: str) -> bytes:
    lines = [
        ln.strip()
        for ln in pem_text.strip().splitlines()
        if ln.strip() and not ln.strip().startswith("-----")
    ]
    return base64.b64decode("".join(lines))


def load_keylist(keys_path: pathlib.Path | None = None) -> dict[str, dict[str, Any]]:
    """Load an ades-sign keys.json file keyed by SHA-256 fingerprint of SPKI DER."""
    path = keys_path or DEFAULT_KEYS_PATH
    if not path.is_file():
        return {}
    raw = json.loads(path.read_text(encoding="utf-8"))
    out: dict[str, dict[str, Any]] = {}
    for entry in raw.get("keys", []):
        pub = entry.get("public", "")
        if not pub:
            continue
        der = _pem_to_der(pub)
        fp = hashlib.sha256(der).hexdigest()
        out[fp] = {**entry, "fingerprint": fp, "spki_der": der}
    return out


def _is_key_current(entry: dict[str, Any], today: dt.date | None = None) -> tuple[bool, str | None]:
    if entry.get("retired"):
        return False, "retired key"
    expires = entry.get("expires")
    if expires:
        exp_date = dt.date.fromisoformat(str(expires)[:10])
        now_date = today or dt.datetime.now(dt.timezone.utc).date()
        if now_date > exp_date:
            return False, f"expired key ({expires})"
    return True, None


def _verify_sig_crypto(entry: dict[str, Any], alg: str, sig_digest: bytes, sig_bytes: bytes) -> tuple[bool, str]:
    """Verify cryptographic signature using pyca/cryptography."""
    if entry.get("alg") != alg:
        return False, f"algorithm mismatch ({alg} != {entry.get('alg')})"

    try:
        from cryptography.exceptions import InvalidSignature
        from cryptography.hazmat.primitives import serialization
    except ImportError:
        return False, "cryptography library not installed"

    if alg == "ed25519":
        try:
            pub = serialization.load_der_public_key(entry["spki_der"])
            pub.verify(sig_bytes, CONTEXT + b"\x00" + sig_digest)
            return True, "valid"
        except InvalidSignature:
            return False, "invalid signature"
        except Exception as exc:
            return False, f"verify error: {exc}"

    if alg in ("ml-dsa-65", "mldsa65-ed25519-sha512"):
        try:
            import ades_sign  # type: ignore[import-not-found]
            _ = ades_sign
            return False, "use ades_sign for post-quantum keys"
        except ImportError:
            return False, f"algorithm {alg} requires ades-sign / cryptography>=47"

    return False, f"unsupported algorithm {alg}"


def _ssl_context() -> ssl.SSLContext:
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


def _github_token() -> str | None:
    for var in ("RUBIN_VERIFY_TOKEN", "GITHUB_TOKEN", "GH_TOKEN"):
        val = os.environ.get(var, "").strip()
        if val:
            return val
    try:
        proc = subprocess.run(
            ["gh", "auth", "token"],
            check=False,
            capture_output=True,
            text=True,
            timeout=10,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        pass
    return None


def verify_online_rubin(
    data: bytes,
    filename: str,
    token: str | None = None,
    timeout: int = 30,
) -> dict[str, Any]:
    """Verify a signed PSV against Rubin's official /verify-discovery/api/verify endpoint."""
    tok = token or _github_token()
    if not tok:
        return {"status": "unavailable", "reason": "no GitHub token available for online Rubin verification"}

    boundary = f"skydex-{uuid.uuid4().hex}"
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
        f"Content-Type: text/plain\r\n\r\n"
    ).encode("utf-8") + data + f"\r\n--{boundary}--\r\n".encode("utf-8")

    req = urllib.request.Request(
        RUBIN_VERIFY_URL,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {tok}",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "User-Agent": "skydex-verify/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=_ssl_context()) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:240]
        return {"status": "unavailable", "reason": f"Rubin verify HTTP {exc.code}: {detail}"}
    except Exception as exc:
        return {"status": "unavailable", "reason": f"Rubin verify request failed: {exc}"}

    files = payload.get("files") or []
    if not files:
        return {"status": "unavailable", "reason": "empty response from Rubin verify endpoint"}
    rec = files[0]
    sigs = rec.get("signatures") or []
    valid_sigs = [s for s in sigs if s.get("status") == "valid"]
    if rec.get("valid") and valid_sigs:
        sig = valid_sigs[0]
        meta = extract_psv_metadata(data)
        return {
            "status": "verified",
            "method": "rubin-api",
            "valid": True,
            "digest": _extract_digest_from_report(rec.get("report") or []) or rec.get("sha512"),
            "key": sig.get("key") or "",
            "fingerprint": sig.get("fingerprint") or "",
            "alg": sig.get("alg") or "",
            "signedAt": sig.get("time") or "",
            "claims": sig.get("claims") or [],
            "trkSubs": meta["trkSubs"],
            "tno": meta["tno"] or filename.endswith(".tno.psv"),
        }
    return {
        "status": "invalid",
        "method": "rubin-api",
        "valid": False,
        "reason": rec.get("reason") or "Rubin verify endpoint reported invalid signature",
        "signatures": sigs,
    }


def _extract_digest_from_report(report_lines: list[str]) -> str | None:
    for ln in report_lines:
        if ln.startswith("digest: sha512 "):
            return ln.split("digest: sha512 ", 1)[1].strip()
    return None


def verify_psv_bytes(
    data: bytes,
    filename: str = "file.psv",
    keys_path: pathlib.Path | None = None,
    allow_online: bool = False,
    required_claims: tuple[str, ...] = REQUIRED_CLAIMS,
    token: str | None = None,
) -> dict[str, Any]:
    """
    Verify an ADES PSV byte buffer.

    Returns a dict with `status` in:
      - "unsigned": no X-ADES-SIG block
      - "verified": cryptographically valid Rubin SARC signature
      - "invalid": malformed X-ADES-SIG block or invalid/tampered signature
      - "unverified": structurally valid X-ADES-SIG block, but key not in local keylist (and offline)
      - "unavailable": online check attempted but service/token unavailable
    """
    if not has_ades_sig(data):
        return {"status": "unsigned", "valid": False}

    try:
        parsed = parse_ades_sig(data)
    except MalformedAdesSig as exc:
        return {"status": "invalid", "valid": False, "reason": str(exc)}

    meta = extract_psv_metadata(data)
    keylist = load_keylist(keys_path)

    # Try offline verification first if ades_sign is installed (handles all algorithms incl. PQ)
    if keylist:
        try:
            import ades_sign  # type: ignore[import-not-found]
            kl_path = keys_path or DEFAULT_KEYS_PATH
            res = ades_sign.verify(
                data,
                ades_sign.load_keylist(str(kl_path)),
                policy={"require": [{"role": "rubin-sarc-service", "claims": list(required_claims)}]},
            )
            if res.valid and res.requirements and res.requirements[0].met_by is not None:
                sig = res.signature(res.requirements[0].met_by)
                sig_time = next((v for k, v in sig.attrs if k == "time"), "")
                return {
                    "status": "verified",
                    "method": "offline-ades-sign",
                    "valid": True,
                    "digest": res.digest.hex() if res.digest else parsed["digest"],
                    "key": sig.key["name"] if sig.key else "",
                    "fingerprint": sig.fingerprint,
                    "alg": sig.alg,
                    "signedAt": sig_time,
                    "claims": list(sig.claims),
                    "trkSubs": meta["trkSubs"],
                    "tno": meta["tno"] or filename.endswith(".tno.psv"),
                }
            # Distinguish unknown key vs genuine cryptographic failure
            if all(s.key is None for s in res.signatures):
                pass  # fall through to online if allowed
            else:
                reasons = [f"sig {s.number}: {s.status}" for s in res.signatures]
                return {
                    "status": "invalid",
                    "method": "offline-ades-sign",
                    "valid": False,
                    "reason": "; ".join(reasons) or res.error or "signature failed policy",
                }
        except ImportError:
            pass

        # Built-in offline Ed25519 verification via pyca/cryptography
        any_known_key = False
        failure_reasons: list[str] = []
        for s in parsed["signatures"]:
            entry = keylist.get(s["fingerprint"])
            if not entry:
                continue
            any_known_key = True
            current, why = _is_key_current(entry)
            if not current:
                failure_reasons.append(f"sig {s['number']}: {why}")
                continue
            ok, reason = _verify_sig_crypto(entry, s["alg"], s["sig_digest"], s["sig_bytes"])
            if not ok:
                failure_reasons.append(f"sig {s['number']}: {reason}")
                continue
            if not set(required_claims).issubset(set(s["claims"])):
                missing = sorted(set(required_claims) - set(s["claims"]))
                failure_reasons.append(f"sig {s['number']}: missing claims {', '.join(missing)}")
                continue
            return {
                "status": "verified",
                "method": "offline-ed25519",
                "valid": True,
                "digest": parsed["digest"],
                "key": entry.get("name", ""),
                "fingerprint": s["fingerprint"],
                "alg": s["alg"],
                "signedAt": s["time"] or "",
                "claims": s["claims"],
                "trkSubs": meta["trkSubs"],
                "tno": meta["tno"] or filename.endswith(".tno.psv"),
            }
        if any_known_key:
            return {
                "status": "invalid",
                "method": "offline-ed25519",
                "valid": False,
                "reason": "; ".join(failure_reasons) or "signature verification failed",
            }

    # Key not present in local keylist: try online Rubin verification if permitted
    if allow_online:
        return verify_online_rubin(data, filename, token=token)

    first = parsed["signatures"][0] if parsed["signatures"] else {}
    return {
        "status": "unverified",
        "valid": False,
        "reason": f"key {first.get('fingerprint', '?')[:12]}... not in local keylist (run with --online or add public key to rubin_keys.json)",
        "digest": parsed["digest"],
        "fingerprint": first.get("fingerprint", ""),
        "alg": first.get("alg", ""),
        "signedAt": first.get("time", ""),
        "claims": first.get("claims", []),
        "trkSubs": meta["trkSubs"],
        "tno": meta["tno"] or filename.endswith(".tno.psv"),
    }


def verify_psv_file(
    path: pathlib.Path,
    keys_path: pathlib.Path | None = None,
    allow_online: bool = False,
    token: str | None = None,
) -> dict[str, Any]:
    data = path.read_bytes()
    res = verify_psv_bytes(
        data,
        filename=path.name,
        keys_path=keys_path,
        allow_online=allow_online,
        token=token,
    )
    res["sha256"] = hashlib.sha256(data).hexdigest()
    return res


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Rubin X-ADES-SIG:v1 signed ADES PSV files.")
    ap.add_argument("files", nargs="+", type=pathlib.Path)
    ap.add_argument("--keys", type=pathlib.Path, default=DEFAULT_KEYS_PATH)
    ap.add_argument("--online", action="store_true", help="Fall back to Rubin's /verify-discovery/api/verify endpoint")
    ap.add_argument("--json", action="store_true", dest="as_json", help="Print JSON output")
    args = ap.parse_args()

    rc = 0
    results = []
    for f in args.files:
        res = verify_psv_file(f, keys_path=args.keys, allow_online=args.online)
        res["file"] = str(f)
        results.append(res)
        if res["status"] == "invalid":
            rc = 1
        elif res["status"] != "verified" and rc == 0:
            rc = 2

    if args.as_json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            st = r["status"].upper()
            if r["status"] == "verified":
                claims = ", ".join(r.get("claims") or [])
                print(
                    f"[{st}] {r['file']} ({r.get('method')}) | key={r.get('key')} "
                    f"| time={r.get('signedAt')} | claims={claims} | trkSubs={','.join(r.get('trkSubs') or [])}"
                )
            else:
                print(f"[{st}] {r['file']}: {r.get('reason', '')}")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())

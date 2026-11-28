"""M0: provenance with manifest authentication (§3 M0, v0.2.7).

Stage B change B1: manifest-name and anchor regexes use fullmatch, so a trailing
newline (e.g. "SHA256SUMS\n") is rejected rather than accepted by `$`.

Order (fail closed):
  1. Authenticate SHA256SUMS against an owner-controlled trust anchor supplied
     independently of the bundle: the expected SHA-256 of SHA256SUMS, given at run time.
     An anchor stored inside the bundle is rejected.  (Signature mode is not implemented
     in Stage A and fails closed.)
  2. Only then read the manifest entries and hash-check each listed file.
  3. Only then may inputs be used.
"""
import hashlib
import os
import re


HEX64 = re.compile(r"^[0-9a-f]{64}$")
MANIFEST_NAME_RE = re.compile(r"^[A-Za-z0-9._-]{1,128}$")

# Test seam (R2): called as _HOOK(event, path) after bytes are read; None in normal use.
_HOOK = None


def _read_inside(path, root_real, event="input_read"):
    """Read a bundle entry once (R2 F4).  Returns (status, bytes|None).

    The bytes that are hashed are the bytes returned to the caller; nothing is re-read.
    The opened handle must be the in-bundle real file: its (st_dev, st_ino) must equal
    those of the realpath, which must lie inside the bundle both before and after reading."""
    if not _inside(path, root_real):
        return "ESCAPES_BUNDLE", None
    if not os.path.isfile(path):
        return "MISSING", None
    try:
        with open(path, "rb") as f:
            st1 = os.fstat(f.fileno())
            data = f.read()
    except OSError:
        return "UNREADABLE", None
    if _HOOK is not None:
        _HOOK(event, path)
    rp = os.path.realpath(path)
    if not _inside(rp, root_real):
        return "ESCAPES_BUNDLE", None
    try:
        st2 = os.stat(rp)
    except OSError:
        return "CHANGED_DURING_READ", None
    if (st1.st_dev, st1.st_ino) != (st2.st_dev, st2.st_ino):
        return "CHANGED_DURING_READ", None
    return "READ", data


def _inside(path, root):
    path, root = os.path.realpath(path), os.path.realpath(root)
    try:
        return os.path.normcase(os.path.commonpath([path, root])) == os.path.normcase(root)
    except ValueError:  # different drives on Windows: cannot be inside
        return False


def authenticate(bundle_dir, manifest_name="SHA256SUMS", anchor_digest=None, anchor_file=None,
                 mechanism="digest", return_inputs=False):
    """Returns the provenance record; with return_inputs=True returns (record, inputs) where
    inputs maps each verified entry name to the exact bytes that were hashed (R2 F4).
    Callers must use those bytes, never re-open the files."""
    rec, inputs = _authenticate(bundle_dir, manifest_name, anchor_digest, anchor_file, mechanism)
    if rec["status"] != "PASS":
        inputs = {}
    return (rec, inputs) if return_inputs else rec


def _authenticate(bundle_dir, manifest_name, anchor_digest, anchor_file, mechanism):
    inputs = {}
    rec = {"mechanism": mechanism, "manifest": manifest_name, "status": "FAIL", "files": [],
           "expected_anchor": None, "computed_manifest_digest": None, "reason": ""}
    if anchor_digest is not None and anchor_file is not None:  # R1: ambiguous anchor
        rec["reason"] = "both an anchor digest and an anchor file were supplied; ambiguous, failing closed"
        return rec, inputs
    if mechanism != "digest":
        rec["reason"] = "only the digest mechanism is implemented in Stage A; failing closed"
        return rec, inputs
    if anchor_file is not None:
        if _inside(anchor_file, bundle_dir):
            rec["reason"] = "trust anchor file is inside the bundle; not an independent anchor"
            return rec, inputs
        try:
            with open(anchor_file, "r", encoding="utf-8") as f:
                anchor_digest = f.read().strip().split()[0]
        except (OSError, IndexError):
            rec["reason"] = "trust anchor file unreadable or empty"
            return rec, inputs
    if anchor_digest is None:
        rec["reason"] = "no trust anchor supplied"
        return rec, inputs
    anchor_digest = anchor_digest.strip().lower()
    rec["expected_anchor"] = anchor_digest
    if not HEX64.fullmatch(anchor_digest):
        rec["reason"] = "trust anchor is not a 64-hex SHA-256 digest"
        return rec, inputs
    # R3: the manifest must be a plain file name inside the bundle (no separators, drive,
    # traversal or symlink escape); it is read once, through the same contained reader as inputs.
    if (not isinstance(manifest_name, str) or not MANIFEST_NAME_RE.fullmatch(manifest_name)
            or manifest_name in (".", "..")):
        rec["reason"] = "manifest name must be a plain file name inside the bundle"
        return rec, inputs
    mpath = os.path.join(bundle_dir, manifest_name)
    st_read, mbytes = _read_inside(mpath, os.path.realpath(bundle_dir), event="manifest_read")
    if st_read != "READ":
        rec["reason"] = {"ESCAPES_BUNDLE": "manifest resolves outside the bundle",
                         "MISSING": "manifest missing"}.get(st_read, f"manifest not readable inside the bundle ({st_read})")
        return rec, inputs
    # R2 F4 preserved: hash and parse exactly these bytes.
    got = hashlib.sha256(mbytes).hexdigest()
    rec["computed_manifest_digest"] = got
    if got != anchor_digest:
        rec["reason"] = "manifest digest does not match the trust anchor; no entry used"
        return rec, inputs
    # manifest authenticated: parse only the authenticated bytes
    try:
        lines = mbytes.decode("utf-8").splitlines()
    except UnicodeDecodeError:
        rec["reason"] = "authenticated manifest is not valid UTF-8"
        return rec, inputs
    ok = True
    seen = set()
    root_real = os.path.realpath(bundle_dir)
    for ln in lines:
        if not ln.strip():
            continue
        m = re.match(r"^([0-9a-f]{64}) [ *](.+)$", ln)
        if not m:
            rec["files"].append({"line": ln, "status": "MALFORMED"})
            ok = False
            continue
        digest, name = m.group(1), m.group(2)
        parts = name.replace("\\", "/").split("/")
        # R1: reject absolute, drive-qualified (e.g. "C:foo"), traversal and empty components
        if (os.path.isabs(name) or name.startswith(("/", "\\")) or ":" in name
                or any(x in ("", ".", "..") for x in parts)):
            rec["files"].append({"name": name, "status": "REJECTED_PATH"})
            ok = False
            continue
        key = "/".join(parts).casefold()
        if key in seen:  # R1: duplicate entry (case-insensitive) is ambiguous
            rec["files"].append({"name": name, "status": "DUPLICATE_ENTRY"})
            ok = False
            continue
        seen.add(key)
        p = os.path.join(bundle_dir, *parts)
        st_read, data = _read_inside(p, root_real)  # R1 containment + R2 read-once
        if st_read != "READ":
            rec["files"].append({"name": name, "status": st_read})
            ok = False
            continue
        h = hashlib.sha256(data).hexdigest()
        st = "MATCH" if h == digest else "DIFFER"
        ok &= st == "MATCH"
        if st == "MATCH":
            inputs[name] = data
        rec["files"].append({"name": name, "status": st, "expected": digest, "computed": h})
    # informational: files present in the bundle but not listed (not inputs; status unaffected)
    listed = seen | {manifest_name.casefold()}
    unlisted = []
    for r, _, fs in os.walk(bundle_dir):
        for fn in fs:
            rel = os.path.relpath(os.path.join(r, fn), bundle_dir).replace(os.sep, "/")
            if rel.casefold() not in listed:
                unlisted.append(rel)
    rec["unlisted_files"] = sorted(unlisted)
    rec["status"] = "PASS" if ok and rec["files"] else "FAIL"
    rec["reason"] = "manifest authenticated; all entries match" if rec["status"] == "PASS" else "manifest authenticated; entry check failed"
    return rec, inputs

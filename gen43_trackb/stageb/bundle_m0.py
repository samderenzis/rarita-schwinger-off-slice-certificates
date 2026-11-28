"""Stage B M0 on the real off-slice bundle (Option B anchor; see the authorization record).

Chain of trust (fail closed at every step):
  1. OWNER DIGEST: the owner supplies the SHA-256 of the bundle zip, computed on his own PC.
  2. The zip is read ONCE; its bytes are hashed and compared with the owner digest.
     Nothing in the zip is looked at before this check passes.
  3. Every member name is checked (no absolute, drive, backslash, '.', '..' or empty parts,
     no symlink entries, no duplicates, everything under one top folder).
  4. The SHA-256 of the manifest member, taken from the verified zip bytes, is the DERIVED ANCHOR.
  5. The verified members are written into a fresh staging directory. The manifest's entries are
     relative to the folder ABOVE the top folder, so the staging root is that folder and the
     manifest bytes (unchanged) are also placed at the staging root under their own name.
  6. M0 (Stage A code, plus the B1 fullmatch fix) authenticates the staged manifest against the
     derived anchor and checks every entry, read-once.  Callers use only the bytes M0 returns.

Nothing here executes frozen code.
"""
import hashlib
import io
import os
import re
import stat
import zipfile

from .. import m0_provenance as M0

HEX64 = re.compile(r"[0-9a-f]{64}")
TOP = "rarita-schwinger-off-slice"
MANIFEST_MEMBER = TOP + "/SHA256SUMS.txt"
MANIFEST_NAME = "SHA256SUMS.txt"


class BundleError(Exception):
    pass


def _check_member_name(name):
    if not isinstance(name, str) or not name:
        return "empty name"
    if "\\" in name or ":" in name or name.startswith("/"):
        return "backslash, drive or absolute"
    parts = name.rstrip("/").split("/")
    if any(p in ("", ".", "..") for p in parts):
        return "empty, '.' or '..' component"
    if parts[0] != TOP:
        return "not under the expected top folder"
    return None


def stage(zip_path, owner_zip_digest, staging_dir):
    """Returns (record, inputs).  inputs maps manifest entry name -> verified bytes (empty on FAIL)."""
    rec = {
        "anchor_derivation": "owner_zip_digest -> SHA256SUMS member digest",
        "owner_zip_digest": None,
        "computed_zip_digest": None,
        "zip_check": "FAIL",
        "member_check": "NOT RUN",
        "derived_anchor": None,
        "manifest_member": MANIFEST_MEMBER,
        "staging_layout": "staging root = folder above '%s'; manifest bytes also placed at root as '%s'" % (TOP, MANIFEST_NAME),
        "m0": None,
        "status": "FAIL",
        "reason": "",
    }
    if not isinstance(owner_zip_digest, str):
        rec["reason"] = "no owner zip digest"
        return rec, {}
    d = owner_zip_digest.strip().lower()
    rec["owner_zip_digest"] = d
    if not HEX64.fullmatch(d):
        rec["reason"] = "owner zip digest is not a 64-hex SHA-256"
        return rec, {}
    with open(zip_path, "rb") as f:
        zbytes = f.read()  # read once; everything below uses these bytes
    got = hashlib.sha256(zbytes).hexdigest()
    rec["computed_zip_digest"] = got
    if got != d:
        rec["reason"] = "zip digest does not match the owner digest; nothing in the zip was used"
        return rec, {}
    rec["zip_check"] = "PASS"
    z = zipfile.ZipFile(io.BytesIO(zbytes))
    members = {}
    seen = set()
    for info in z.infolist():
        # B6.1: check the raw name too. On Windows, zipfile turns "\\" into "/" in info.filename
        # (orig_filename keeps the raw name), so checking only filename was weaker there than on Linux.
        why = _check_member_name(info.filename) or _check_member_name(getattr(info, "orig_filename", info.filename))
        if why:
            rec["member_check"] = "FAIL"
            rec["reason"] = "unsafe member name (%s): %r" % (why, getattr(info, "orig_filename", info.filename))
            return rec, {}
        mode = (info.external_attr >> 16) & 0xFFFF
        if stat.S_ISLNK(mode):
            rec["member_check"] = "FAIL"
            rec["reason"] = "symlink member: %r" % info.filename
            return rec, {}
        key = info.filename.rstrip("/").casefold()
        if key in seen:
            rec["member_check"] = "FAIL"
            rec["reason"] = "duplicate member: %r" % info.filename
            return rec, {}
        seen.add(key)
        if not info.is_dir():
            members[info.filename] = z.read(info)
    rec["member_check"] = "PASS"
    if MANIFEST_MEMBER not in members:
        rec["reason"] = "manifest member missing"
        return rec, {}
    mbytes = members[MANIFEST_MEMBER]
    rec["derived_anchor"] = hashlib.sha256(mbytes).hexdigest()
    if os.path.exists(staging_dir):
        raise BundleError("staging directory must not exist already")
    os.makedirs(staging_dir)
    for name, b in sorted(members.items()):
        p = os.path.join(staging_dir, *name.split("/"))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(b)
    with open(os.path.join(staging_dir, MANIFEST_NAME), "wb") as f:
        f.write(mbytes)
    m0rec, inputs = M0.authenticate(staging_dir, manifest_name=MANIFEST_NAME,
                                    anchor_digest=rec["derived_anchor"], return_inputs=True)
    # cross-check: every M0-verified input equals the corresponding verified zip member
    for name, b in inputs.items():
        if members.get(name) != b:
            rec["m0"] = m0rec
            rec["reason"] = "M0 input differs from verified zip member: %r" % name
            return rec, {}
    rec["m0"] = m0rec
    if m0rec["status"] == "PASS":
        rec["status"] = "PASS"
        rec["reason"] = "owner zip digest matched; manifest authenticated against derived anchor; all entries match"
        return rec, inputs
    rec["reason"] = "M0: " + m0rec["reason"]
    return rec, {}


def input_record(inputs):
    """Deterministic {name: sha256} for verified inputs; this is what certificates bind to."""
    return {n: hashlib.sha256(b).hexdigest() for n, b in sorted(inputs.items())}

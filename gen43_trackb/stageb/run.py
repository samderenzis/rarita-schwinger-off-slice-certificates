"""Stage B runner: M0 on the real bundle, M2-B certificates, M-V verification, negative controls.

  python -m gen43_trackb stageb --zip ZIP --owner-zip-digest HEX --out OUT [--regenerate]

Without --regenerate (standard library only) the shipped certificates in
gen43_trackb/stageb/certificates/ are verified. With --regenerate (needs SymPy 1.14) the generator
rebuilds them and the run reports whether they are byte-identical to the shipped ones.
Deterministic outputs: OUT/deterministic/ (+ its SHA256SUMS). OUT/run_manifest.json differs by machine.
"""
import datetime
import json
import os
import platform
import shutil
import sys
import tempfile

from .. import __version__, canon
from ..mv import verifier as MV
from . import bundle_m0 as BM
from . import m2b_negative as NEG

HERE = os.path.dirname(os.path.abspath(__file__))
SHIPPED = os.path.join(HERE, "certificates")


def _safe(name):
    return "".join(ch if ch.isalnum() or ch in "-_.=" else "_" for ch in name)


def load_shipped():
    certs = []
    for fn in sorted(os.listdir(SHIPPED)):
        if fn.endswith(".json"):
            with open(os.path.join(SHIPPED, fn), "rb") as f:
                certs.append(json.loads(f.read().decode("utf-8")))
    return certs


def write_certs(certs, d):
    os.makedirs(d, exist_ok=True)
    hashes = {}
    for c in certs:
        hashes[c["claim_id"]] = canon.write(os.path.join(d, _safe(c["claim_id"]) + ".json"), c)
    return hashes


def run(zip_path, owner_digest, out, regenerate=False, log=print):
    if os.path.exists(out):
        shutil.rmtree(out)
    det = os.path.join(out, "deterministic")
    os.makedirs(det)
    tmp = tempfile.mkdtemp(prefix="gen43_stageb_")
    try:
        rec, inputs = BM.stage(zip_path, owner_digest, os.path.join(tmp, "bundle"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    canon.write(os.path.join(det, "m0_record.json"), rec)
    log(f"M0: {rec['status']}  ({rec['reason']})")
    if rec["status"] != "PASS":
        log("Stage B stops: M0 failed closed; no certificate was generated or verified.")
        return 2
    m0 = rec["m0"]
    log(f"    owner zip digest {rec['owner_zip_digest']}  (zip check {rec['zip_check']})")
    log(f"    derived anchor (SHA-256 of SHA256SUMS.txt) {rec['derived_anchor']}")
    log(f"    manifest entries: {sum(f['status'] == 'MATCH' for f in m0['files'])}/{len(m0['files'])} MATCH; "
        f"unlisted: {m0['unlisted_files']}")
    ir = BM.input_record(inputs)
    canon.write(os.path.join(det, "verified_inputs.json"), ir)

    shipped = load_shipped()
    regen_status = "NOT RUN"
    certs = shipped
    if regenerate:
        try:
            from . import m2b_generate as GEN
        except ImportError as e:
            log(f"regenerate: SymPy not available ({e}); verifying the shipped certificates only")
            regen_status = "NOT RUN (SymPy missing)"
        else:
            fresh = GEN.certificates(ir)
            a = sorted((c["claim_id"], canon.to_bytes(c)) for c in fresh)
            b = sorted((c["claim_id"], canon.to_bytes(c)) for c in shipped)
            regen_status = "MATCH" if a == b else "DIFFER"
            log(f"regenerate: {len(fresh)} certificates; byte-identical to shipped: {regen_status}")
            certs = sorted(fresh, key=lambda c: _safe(c["claim_id"]) + ".json")   # same order as the shipped load
    hashes = write_certs(certs, os.path.join(det, "certificates"))
    batch = MV.verify_batch(certs, ir, inputs)
    vdir = os.path.join(det, "verifier")
    os.makedirs(vdir)
    for r in batch["results"]:
        canon.write(os.path.join(vdir, _safe(r["claim_id"]) + ".json"), r)
    log(f"M-V: batch structure {batch['batch_structure_status']}; all claims certified: {batch['all_claims_certified']}")
    for r in batch["results"]:
        log(f"    {r['claim_id']:40s} {r['verdict']:12s} inputs {r['input_hashes_status']}")
    negs = []
    neg_ok = True
    for c, exp, note in NEG.negatives(certs):
        r = MV.verify_one(c, ir, inputs)   # negative controls test one certificate's own checks
        ok = NEG.matches(r["verdict"], exp)
        neg_ok &= ok
        negs.append({"claim_id": c["claim_id"], "expected": exp, "verdict": r["verdict"], "pass": ok, "note": note,
                     "reason": r["reason"]})
    canon.write(os.path.join(det, "negative_controls.json"), negs)
    log(f"negative controls: {sum(n['pass'] for n in negs)}/{len(negs)} give the expected verdict")
    report = {
        "stage": "B (M2-B symbolic prerequisites)", "package_version": __version__, "verifier_version": MV.VERIFIER_VERSION,
        "m0_status": rec["status"], "derived_anchor": rec["derived_anchor"], "owner_zip_digest": rec["owner_zip_digest"],
        "certificate_sha256": hashes, "batch_structure_status": batch["batch_structure_status"],
        "all_claims_certified": batch["all_claims_certified"],
        "verdicts": {r["claim_id"]: r["verdict"] for r in batch["results"]},
        "negative_controls_all_pass": neg_ok, "negative_controls": len(negs),
        "scope_note": ("CERTIFIED means M-V checked the stated exact identity in the declared ring. It is not human "
                       "verification and does not establish any G-5 or R-4 conclusion beyond the stated claims; "
                       "U1-U31 are unchanged."),
    }
    canon.write(os.path.join(det, "stage_b_report.json"), report)
    lines = []
    for root, _, files in os.walk(det):
        for fn in files:
            p = os.path.join(root, fn)
            rel = os.path.relpath(p, det).replace(os.sep, "/")
            lines.append(f"{canon.sha256_file(p)}  {rel}\n")
    with open(os.path.join(det, "SHA256SUMS"), "wb") as f:
        f.write("".join(sorted(lines, key=lambda s: s[66:])).encode("utf-8"))
    digest = canon.sha256_file(os.path.join(det, "SHA256SUMS"))
    manifest = {"python": platform.python_version(), "platform": f"{platform.system()} {platform.machine()}",
                "time_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
                "regenerate": regen_status, "package_version": __version__}
    try:
        import sympy
        manifest["sympy"] = sympy.__version__
    except ImportError:
        manifest["sympy"] = None
    with open(os.path.join(out, "run_manifest.json"), "wb") as f:
        f.write(canon.to_bytes(manifest))
    ok = batch["all_claims_certified"] and neg_ok
    log("STAGE B CHECKS ALL PASS" if ok else "STAGE B CHECKS: FAILURES (see deterministic/)")
    log(f"deterministic SHA256SUMS sha256: {digest}")
    return 0 if ok else 1

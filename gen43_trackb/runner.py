"""Runner (M6).  Usage (from the folder that contains gen43_trackb/):

  python -m gen43_trackb stageb --zip ZIP --owner-zip-digest HEX --out OUTDIR [--regenerate]   (Stage B)

  python -m gen43_trackb selftest --out OUTDIR
  python -m gen43_trackb verify CERT.json [CERT.json ...]
  python -m gen43_trackb oracle --lam2 1/2 --m 1
  python -m gen43_trackb m0 --bundle DIR --anchor <64-hex digest of DIR/SHA256SUMS>

Outputs of `selftest`:
  OUTDIR/deterministic/...  canonical, byte-identical across machines (class 1)
  OUTDIR/deterministic/SHA256SUMS   covers class (1) only
  OUTDIR/run_manifest.json  environment, versions, timestamp (class 2; expected to differ)
"""
import argparse
import datetime
import os
import platform
import shutil
import sys

from . import DESIGN_SHA256, __version__, canon
from . import fixtures as FX
from . import m0_provenance as M0
from . import m1_slice_oracle as M1
from .mv import verifier as MV

EXIT_CRITERIA = {
    1: "irreducibility certificates accepted when valid, rejected when invalid",
    2: "exact ZERO vs nonzero decisions on algebraic fixtures",
    3: "correct primitive-element checks",
    4: "correct splitting on reducible submitted polynomials",
    5: "INCONCLUSIVE whenever irreducibility or field construction cannot be certified",
    6: "CONTAINMENT FAILED for S1/S2",
    7: "K-Y/K-EX/K-UN/K-RG accept or INCONCLUSIVE correctly on known toy systems",
    8: "M0 fails closed on missing/mismatched anchor and on consistently replaced file+entry",
    9: "QSQRT rejects or normalizes d = 1 and square radicands",
    "R-F1": "R1 Finding 1: Krawczyk claims contract (empty/unknown/mixed/duplicate never CERTIFIED)",
    "R-F2": "R1 Finding 2 + dependency rule: duplicate/invalid ids, hash binding, transitive deps, cycles",
    "R-H": "R1 hardening: boxes, Krawczyk edges, matrices, AEVAL, irreducibility, QSQRT input contracts",
    "R-M0": "R1 M0 security: traversal, absolute/drive paths, duplicates, ambiguous anchor, malformed/empty manifest",
    "R2-F3": "R2 Finding 3: empty/incomplete evidence collections never CERTIFIED (generators, intervals, subdivisions, ...)",
    "R2-F4": "R2 Finding 4: M0 hashes and parses the same authenticated bytes (manifest/input replacement races)",
    "R3-M0": "R3: manifest must be a plain file name inside the bundle (no traversal, absolute, drive or subdirectory names)",
}


def _safe(name):
    return "".join(ch if ch.isalnum() or ch in "-_.=" else "_" for ch in name)


def _write_bytes(path, b):
    with open(path, "wb") as f:
        f.write(b)


def _m0_fixtures(base):
    """Build synthetic bundles and run M0 on each.  Returns list of (name, record, expected)."""
    if os.path.exists(base):
        shutil.rmtree(base)
    os.makedirs(base)
    anchors = os.path.join(base, "owner_anchors")  # outside every bundle
    os.makedirs(anchors)

    def bundle(name, files):
        d = os.path.join(base, name)
        os.makedirs(d)
        lines = []
        for fn, content in sorted(files.items()):
            _write_bytes(os.path.join(d, fn), content)
            lines.append(f"{canon.sha256_bytes(content)}  {fn}\n")
        _write_bytes(os.path.join(d, "SHA256SUMS"), "".join(lines).encode("utf-8"))
        return d

    good_files = {"input_a.txt": b"synthetic frozen input A\n", "input_b.txt": b"synthetic frozen input B\n"}
    good = bundle("good", good_files)
    anchor = canon.sha256_file(os.path.join(good, "SHA256SUMS"))
    _write_bytes(os.path.join(anchors, "good.anchor"), (anchor + "\n").encode())
    cases = []
    cases.append(("M0-good-anchor-digest", M0.authenticate(good, anchor_digest=anchor), "PASS"))
    cases.append(("M0-good-anchor-file-outside", M0.authenticate(good, anchor_file=os.path.join(anchors, "good.anchor")), "PASS"))
    cases.append(("M0-missing-anchor", M0.authenticate(good), "FAIL"))
    cases.append(("M0-malformed-anchor", M0.authenticate(good, anchor_digest="not-a-digest"), "FAIL"))
    cases.append(("M0-mismatched-anchor", M0.authenticate(good, anchor_digest="0" * 64), "FAIL"))
    # consistently replaced file + manifest entry; owner anchor still the original digest
    repl = bundle("replaced", {"input_a.txt": b"TAMPERED input A\n", "input_b.txt": good_files["input_b.txt"]})
    cases.append(("M0-consistent-replacement", M0.authenticate(repl, anchor_digest=anchor), "FAIL"))
    # anchor stored inside the bundle (not independent)
    _write_bytes(os.path.join(good, "SHA256SUMS.anchor"), (anchor + "\n").encode())
    cases.append(("M0-anchor-inside-bundle", M0.authenticate(good, anchor_file=os.path.join(good, "SHA256SUMS.anchor")), "FAIL"))
    os.remove(os.path.join(good, "SHA256SUMS.anchor"))
    # file tampered without touching the manifest: manifest authenticates, entry check fails
    tam = bundle("tampered", good_files)
    tanchor = canon.sha256_file(os.path.join(tam, "SHA256SUMS"))
    _write_bytes(os.path.join(tam, "input_a.txt"), b"silently changed\n")
    cases.append(("M0-file-tampered", M0.authenticate(tam, anchor_digest=tanchor), "FAIL"))
    cases.append(("M0-signature-mode-fails-closed", M0.authenticate(good, anchor_digest=anchor, mechanism="signature"), "FAIL"))

    # ---- R1 M0 security cases (manifest authenticated; entries hostile) ----
    def raw_bundle(name, files, manifest_text):
        d = os.path.join(base, name)
        os.makedirs(d)
        for fn, content in files.items():
            _write_bytes(os.path.join(d, fn), content)
        _write_bytes(os.path.join(d, "SHA256SUMS"), manifest_text.encode("utf-8"))
        return d, canon.sha256_bytes(manifest_text.encode("utf-8"))

    ha = canon.sha256_bytes(good_files["input_a.txt"])
    _write_bytes(os.path.join(base, "outside.txt"), good_files["input_a.txt"])  # same content, outside the bundle
    # (name, manifest text, expected status, expected status of the hostile entry or None)
    sec = [
        ("R1-M0-traversal", f"{ha}  ../outside.txt\n", "FAIL", "REJECTED_PATH"),
        ("R1-M0-absolute-path", f"{ha}  /etc/outside.txt\n", "FAIL", "REJECTED_PATH"),
        ("R1-M0-drive-qualified", f"{ha}  C:outside.txt\n", "FAIL", "REJECTED_PATH"),
        ("R1-M0-backslash-traversal", f"{ha}  ..\\outside.txt\n", "FAIL", "REJECTED_PATH"),
        ("R1-M0-duplicate-entry", f"{ha}  input_a.txt\n{ha}  input_a.txt\n", "FAIL", "DUPLICATE_ENTRY"),
        ("R1-M0-duplicate-entry-case", f"{ha}  input_a.txt\n{ha}  INPUT_A.txt\n", "FAIL", "DUPLICATE_ENTRY"),
        ("R1-M0-malformed-line", f"{ha}  input_a.txt\nnot a manifest line\n", "FAIL", "MALFORMED"),
        ("R1-M0-empty-manifest", "", "FAIL", None),
        ("R1-M0-dot-component", f"{ha}  ./input_a.txt\n", "FAIL", "REJECTED_PATH"),
        ("R1-M0-clean-single-entry", f"{ha}  input_a.txt\n", "PASS", None),
    ]
    for name, text, exp, entry_exp in sec:
        d, dig = raw_bundle(name, {"input_a.txt": good_files["input_a.txt"], "extra_unlisted.txt": b"x\n"}, text)
        rec = M0.authenticate(d, anchor_digest=dig)
        if entry_exp is not None and entry_exp not in [f.get("status") for f in rec["files"]]:
            rec = {**rec, "status": "UNEXPECTED_ENTRY_STATUS"}  # forces the case to fail: wrong layer rejected it
        cases.append((name, rec, exp))
    # ---- R2 F4: replacement races via the M0 test seam (deterministic, filesystem-independent) ----
    evil = b"EVIL replacement\n"
    rb = bundle("race_manifest", {"input_a.txt": good_files["input_a.txt"]})
    ranchor = canon.sha256_file(os.path.join(rb, "SHA256SUMS"))

    def swap_manifest(event, path):
        if event == "manifest_read":  # attacker swaps input + manifest right after the manifest bytes were read
            _write_bytes(os.path.join(rb, "input_a.txt"), evil)
            _write_bytes(path, f"{canon.sha256_bytes(evil)}  input_a.txt\n".encode())
    M0._HOOK = swap_manifest
    try:
        rec = M0.authenticate(rb, anchor_digest=ranchor)
    finally:
        M0._HOOK = None
    # authenticated (good) manifest is used; the swapped input no longer matches it -> FAIL, evil never accepted
    ok_race = rec["status"] == "FAIL" and all(f.get("expected") != canon.sha256_bytes(evil) for f in rec["files"])
    cases.append(("R2-M0-manifest-replaced-after-read", rec if ok_race else {**rec, "status": "RACE_NOT_HANDLED"}, "FAIL"))

    ib = bundle("race_input", {"input_a.txt": good_files["input_a.txt"]})
    ianchor = canon.sha256_file(os.path.join(ib, "SHA256SUMS"))

    def overwrite_input(event, path):
        if event == "input_read":  # attacker overwrites the input in place after its bytes were read
            _write_bytes(path, evil)
    M0._HOOK = overwrite_input
    try:
        rec, inputs = M0.authenticate(ib, anchor_digest=ianchor, return_inputs=True)
    finally:
        M0._HOOK = None
    ok_in = rec["status"] == "PASS" and inputs.get("input_a.txt") == good_files["input_a.txt"]
    cases.append(("R2-M0-input-overwritten-after-read-uses-verified-bytes", rec if ok_in else {**rec, "status": "VERIFIED_BYTES_NOT_RETURNED"}, "PASS"))
    rec, inputs = M0.authenticate(ib, anchor_digest=ianchor, return_inputs=True)  # now the file on disk is evil
    cases.append(("R2-M0-input-now-tampered", rec if inputs == {} else {**rec, "status": "INPUTS_RETURNED_ON_FAIL"}, "FAIL"))
    pb = bundle("partial", good_files)  # two good inputs, then one is tampered
    panchor = canon.sha256_file(os.path.join(pb, "SHA256SUMS"))
    _write_bytes(os.path.join(pb, "input_b.txt"), b"tampered B\n")
    rec, inputs = M0.authenticate(pb, anchor_digest=panchor, return_inputs=True)
    cases.append(("R2-M0-partial-failure-returns-no-inputs", rec if inputs == {} else {**rec, "status": "PARTIAL_INPUTS_RETURNED"}, "FAIL"))
    nb = bundle("non_utf8", {"input_a.txt": good_files["input_a.txt"]})
    _write_bytes(os.path.join(nb, "SHA256SUMS"), b"\xff\xfe not utf-8\n")
    cases.append(("R2-M0-manifest-not-utf8", M0.authenticate(nb, anchor_digest=canon.sha256_file(os.path.join(nb, "SHA256SUMS"))), "FAIL"))
    # ---- R3: manifest location contract ----
    gman = os.path.join(good, "SHA256SUMS")
    ext = os.path.join(base, "elsewhere")
    os.makedirs(ext)
    shutil.copyfile(gman, os.path.join(ext, "SHA256SUMS"))
    _r = M0.authenticate(good, manifest_name="../elsewhere/SHA256SUMS", anchor_digest=anchor)
    cases.append(("R3-M0-manifest-name-traversal", _r if "plain file name" in _r["reason"] else {**_r, "status": "WRONG_LAYER"}, "FAIL"))
    _r = M0.authenticate(good, manifest_name="sub/SHA256SUMS", anchor_digest=anchor)
    cases.append(("R3-M0-manifest-name-subdir", _r if "plain file name" in _r["reason"] else {**_r, "status": "WRONG_LAYER"}, "FAIL"))
    _r = M0.authenticate(good, manifest_name="..\\elsewhere\\SHA256SUMS", anchor_digest=anchor)
    cases.append(("R3-M0-manifest-name-backslash", _r if "plain file name" in _r["reason"] else {**_r, "status": "WRONG_LAYER"}, "FAIL"))
    _r = M0.authenticate(good, manifest_name="C:SHA256SUMS", anchor_digest=anchor)
    cases.append(("R3-M0-manifest-name-drive", _r if "plain file name" in _r["reason"] else {**_r, "status": "WRONG_LAYER"}, "FAIL"))
    _r = M0.authenticate(good, manifest_name="..", anchor_digest=anchor)
    cases.append(("R3-M0-manifest-name-dotdot", _r if "plain file name" in _r["reason"] else {**_r, "status": "WRONG_LAYER"}, "FAIL"))
    _r = M0.authenticate(good, manifest_name="", anchor_digest=anchor)
    cases.append(("R3-M0-manifest-name-empty", _r if "plain file name" in _r["reason"] else {**_r, "status": "WRONG_LAYER"}, "FAIL"))
    cases.append(("R3-M0-manifest-default-still-passes", M0.authenticate(good, anchor_digest=anchor), "PASS"))
    cases.append(("R1-M0-both-anchor-forms", M0.authenticate(good, anchor_digest=anchor, anchor_file=os.path.join(anchors, "good.anchor")), "FAIL"))
    shutil.rmtree(base)
    return cases


def selftest(out):
    det = os.path.join(out, "deterministic")
    if os.path.exists(det):
        shutil.rmtree(det)
    for sub in ("certificates", "verifier", "m0"):
        os.makedirs(os.path.join(det, sub))
    rows, failures = [], []
    fx = FX.build() + FX.build_r1() + FX.build_r2()
    certs = [f["certificate"] for f in fx]
    batch = MV.verify_batch(certs)
    results = batch["results"]
    if batch["batch_structure_status"] != "PASS":
        failures.append("main-batch-structure")
    for f, r in zip(fx, results):
        c = f["certificate"]
        name = _safe(c["claim_id"])
        try:
            canon.write(os.path.join(det, "certificates", name + ".json"), c)
        except canon.CanonError:  # deliberately non-canonical fixture (e.g. contains a float)
            import json
            _write_bytes(os.path.join(det, "certificates", name + ".json"),
                         (json.dumps(c, sort_keys=True, indent=1) + "\n").encode("utf-8"))
        canon.write(os.path.join(det, "verifier", name + ".json"), r)
        ok = r["verdict"] == f["expected_verdict"] and (f["expected_reason"] is None or f["expected_reason"] in r["reason"])
        got_sub = {k: v["verdict"] for k, v in (r.get("details", {}).get("subclaims") or {}).items()}
        if f.get("expected_subclaims"):
            ok = ok and got_sub == f["expected_subclaims"]
        rows.append({"claim_id": c["claim_id"], "criteria": [str(x) for x in f["criteria"]], "expected": f["expected_verdict"],
                     "expected_reason": f["expected_reason"], "got": r["verdict"], "reason": r["reason"],
                     "expected_subclaims": f.get("expected_subclaims"), "got_subclaims": got_sub or None, "pass": ok})
        if not ok:
            failures.append(c["claim_id"])
    # ---- R1 batch-integrity cases (Finding 2, dependency rule) ----
    os.makedirs(os.path.join(det, "batches"))
    brows = []
    for name, bcerts, exp_verdicts, exp_status in FX.batch_cases() + FX.batch_cases_r2():
        b = MV.verify_batch(bcerts)
        got = [r["verdict"] for r in b["results"]]
        bound = True
        for c, r in zip(bcerts, b["results"]):
            try:
                own = canon.sha256_bytes(canon.to_bytes(c))
            except canon.CanonError:
                own = None
            bound &= r["certificate_sha256"] == own
        ok = got == exp_verdicts and b["batch_structure_status"] == exp_status and bound and len(b["results"]) == len(bcerts)
        canon.write(os.path.join(det, "batches", _safe(name) + ".json"), b)
        brows.append({"case": name, "expected": exp_verdicts, "got": got, "expected_batch_structure_status": exp_status,
                      "got_batch_structure_status": b["batch_structure_status"], "hashes_bound_to_own_certificate": bound, "pass": ok})
        if not ok:
            failures.append(name)
    m0rows = []
    for name, rec, exp in _m0_fixtures(os.path.join(out, "_m0_work")):
        canon.write(os.path.join(det, "m0", _safe(name) + ".json"), rec)
        ok = rec["status"] == exp
        m0rows.append({"case": name, "expected": exp, "got": rec["status"], "reason": rec["reason"], "pass": ok})
        if not ok:
            failures.append(name)
    crit = {}
    for k, desc in EXIT_CRITERIA.items():
        if k == 8:
            rel = [r for r in m0rows if r["case"].startswith("M0-")]
        elif k == "R-M0":
            rel = [r for r in m0rows if r["case"].startswith("R1-M0-")]
        elif k == "R2-F4":
            rel = [r for r in m0rows if r["case"].startswith("R2-M0-")]
        elif k == "R3-M0":
            rel = [r for r in m0rows if r["case"].startswith("R3-M0-")]
        elif k == "R-F2":
            rel = brows
        else:
            rel = [r for r in rows if str(k) in r["criteria"]]
        crit[str(k)] = {"description": desc, "fixtures": len(rel), "all_pass": bool(rel) and all(r["pass"] for r in rel)}
    report = {
        "stage": "A (synthetic fixtures only)",
        "design_baseline_sha256": DESIGN_SHA256,
        "package_version": __version__,
        "verifier_version": MV.VERIFIER_VERSION,
        "fixtures_total": len(rows),
        "m0_cases_total": len(m0rows),
        "fixtures": rows,
        "m0_cases": m0rows,
        "batch_cases_total": len(brows),
        "batch_cases": brows,
        "main_batch_structure_status": batch["batch_structure_status"],
        "main_batch_mathematical_summary": batch["mathematical_summary"],
        "revision": "R3",
        "exit_criteria": crit,
        "all_pass": not failures,
        "failures": failures,
        "scope_note": "Synthetic fixtures only. No G-5 matrices, real parameters or frozen code were used. "
                      "Passing establishes software behaviour on these fixtures, not any mathematical result about G-5 or R-4.",
    }
    canon.write(os.path.join(det, "stage_a_report.json"), report)
    # SHA256SUMS over deterministic files only (class 1)
    lines = []
    for root, _, files in os.walk(det):
        for fn in files:
            if fn == "SHA256SUMS":
                continue
            p = os.path.join(root, fn)
            rel = os.path.relpath(p, det).replace(os.sep, "/")
            lines.append((rel, canon.sha256_file(p)))
    lines.sort()
    sums = "".join(f"{h}  {rel}\n" for rel, h in lines).encode("utf-8")
    _write_bytes(os.path.join(det, "SHA256SUMS"), sums)
    manifest = {
        "class": "run manifest (environment; expected to differ between machines; not evidence)",
        "utc_time": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat(),
        "python": sys.version.split()[0],
        "implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "package_version": __version__,
        "deterministic_SHA256SUMS_sha256": canon.sha256_bytes(sums),
        "command": "selftest",
    }
    canon.write(os.path.join(out, "run_manifest.json"), manifest)
    return report, canon.sha256_bytes(sums)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="gen43_trackb")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("selftest")
    s.add_argument("--out", required=True)
    v = sub.add_parser("verify")
    v.add_argument("certs", nargs="+")
    o = sub.add_parser("oracle")
    o.add_argument("--lam2", required=True)
    o.add_argument("--m", default="1")
    m = sub.add_parser("m0")
    m.add_argument("--bundle", required=True)
    g = m.add_mutually_exclusive_group()
    g.add_argument("--anchor")
    g.add_argument("--anchor-file")
    b = sub.add_parser("stageb", help="Stage B: M0 on the real bundle + M2-B certificates")
    b.add_argument("--zip", required=True)
    b.add_argument("--owner-zip-digest", required=True)
    b.add_argument("--out", required=True)
    b.add_argument("--regenerate", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "stageb":
        from .stageb import run as SB
        return SB.run(a.zip, a.owner_zip_digest, a.out, a.regenerate)
    if a.cmd == "selftest":
        rep, sums = selftest(a.out)
        print(f"Stage A selftest (R3): {rep['fixtures_total']} certificate fixtures, {rep['batch_cases_total']} batch cases, "
              f"{rep['m0_cases_total']} M0 cases; main batch structure {rep['main_batch_structure_status']}")
        for k, c in rep["exit_criteria"].items():
            print(f"  criterion ({k}) {'PASS' if c['all_pass'] else 'FAIL'}  [{c['fixtures']} fixtures]  {c['description']}")
        print("ALL PASS" if rep["all_pass"] else f"FAILURES: {rep['failures']}")
        print(f"deterministic SHA256SUMS sha256: {sums}")
        return 0 if rep["all_pass"] else 1
    if a.cmd == "verify":
        import json
        certs = []
        for p in a.certs:
            with open(p, "r", encoding="utf-8") as f:
                certs.append(json.load(f))
        b = MV.verify_batch(certs)
        sys.stdout.write(canon.dumps(b))
        return 0 if b["batch_structure_status"] == "PASS" else 3  # 3 = batch structure invalid
    if a.cmd == "oracle":
        sys.stdout.write(canon.dumps(M1.certificate(a.lam2, a.m)))
        return 0
    if a.cmd == "m0":
        rec = M0.authenticate(a.bundle, anchor_digest=a.anchor, anchor_file=a.anchor_file)
        sys.stdout.write(canon.dumps(rec))
        return 0 if rec["status"] == "PASS" else 2
    return 1

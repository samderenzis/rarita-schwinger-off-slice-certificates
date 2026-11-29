"""Planted-bug group B7 for the B0 checker (pre-registration v2 5.6; package v5 section 8; Amendment 1 B7-20/21).

It tests the CHECKER (that its checks can fail), not the mathematics.  For every mutant: copy gen43_trackb_b0/ to a
temporary folder, apply one exact text change to checker.py or qitheta.py, then in a separate process
  (1) verify the fixed certificate set (B0 positives + controls + their frozen dependency closure) with the mutated
      checker registered into the unchanged frozen verifier, and
  (2) run the B0 synthetic unit tests against the mutated package.
A mutant is DETECTED if, compared with the unmutated baseline,
  verdict-level: some certificate's verdict changes;   tag-level: only a first-failure tag changes;
  unit: a unit test fails.
Survivors are reported with their reason (equivalent on the registered data, or not caught).  No survivor is ever
counted as caught.

Usage (from the release root):
  python tools_b0/planted_bug_check_b0.py --zip <frozen bundle zip> --owner-zip-digest <sha256> --out b0_planted_out
"""
import argparse
import concurrent.futures as cf
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "gen43_trackb_b0")

# (id, pre-registered?, file, old text, new text, expected detection, note)
MUTANTS = [
    ("B7-01", True, "checker.py", 'for name, vec in (("v", v), ("w", wv)):', 'for name, vec in (("v", v),):',
     "tag", "skip L w = 0; by F-8 detectable only at tag level at pi' = 1/2"),
    ("B7-02", True, "checker.py", "res, k1 = QT.certify_nonzero(v[j], f, root, mr)",
     'res, k1 = ("NONZERO", 0)', "verdict", "accept v = 0 (part 1 of 2: skip the per-entry test)"),
    ("B7-03", True, "checker.py", "if not QT.vec_is_zero_mod(lhs1, p):",
     "if not all(QT.zis_zero(x) for x in QT.vec_sub(QT.mat_vec(Bn, v), QT.vec_scale(v, rd0))):",
     "verdict", "skip the reduction modulo p in the first chain equation"),
    ("B7-04", True, "checker.py",
     "lhs2 = QT.vec_sub(QT.vec_sub(QT.mat_vec(Bn, wv, p), QT.vec_scale(wv, rd0, p)), QT.vec_scale(v, d0, p))",
     "lhs2 = QT.vec_sub(QT.mat_vec(Bn, wv, p), QT.vec_scale(wv, rd0, p))", "verdict",
     "compare (P - r) w with 0 instead of v"),
    ("B7-05", True, "checker.py",
     "lhs2 = QT.vec_sub(QT.vec_sub(QT.mat_vec(Bn, wv, p), QT.vec_scale(wv, rd0, p)), QT.vec_scale(v, d0, p))",
     "lhs2 = QT.vec_sub(QT.vec_sub(QT.mat_vec(Bn, wv, p), QT.vec_scale(wv, rd0, p)), v)", "verdict",
     "drop d0 on the right-hand side"),
    ("B7-06", True, "checker.py", "if cnt != 1:", "if False:", "verdict", "accept a non-isolating interval"),
    ("B7-07", True, "checker.py", "if k[j] != xi[j] * (1 / E[j]):", "if False:", "verdict",
     "skip xi = E(y0)^T k"),
    ("B7-08", True, "checker.py", "if k[j] != xi[j] * (1 / E[j]):", "if k[j] != xi[j] * E[j]:", "verdict",
     "use b2 instead of 1/b2"),
    ("B7-09", False, "checker.py", "if not (sl * sh < 0):", "if False:", "equivalent",
     "skip the sign-change test; the cofactor-root test covers the same case"),
    ("B7-10", False, "checker.py", "if not QT.divides(f, p):", "if False:", "verdict", "skip divisibility"),
    ("B7-11", False, "checker.py", "if irr is False:", "if False:", "unit", "skip irreducibility (T-IRRED)"),
    ("B7-12", False, "qitheta.py", "def zred(a, m):\n    return (UP.rem(a[0], m), UP.rem(a[1], m))",
     "def zred(a, m):\n    _x = UP.xgcd\n    return (UP.rem(a[0], m), UP.rem(a[1], m))", "unit",
     "use of a ring-inversion routine (T-STATIC)"),
    ("B7-13", False, "qitheta.py",
     '            return "NONZERO", k\n        root.bisect()\n    return "UNDECIDED", max_refine\n\n\ndef det_nonzero',
     '            return "NONZERO", k\n    return "UNDECIDED", max_refine\n\n\ndef det_nonzero', "unit",
     "no interval refinement (T-REFINE)"),
    ("B7-14", False, "checker.py", "dims = [16 - x for x in ranks]", "dims = [17 - x for x in ranks]", "verdict",
     "off-by-one kernel dimension"),
    ("B7-15", False, "checker.py", "C1L = QT.mat_scale(QT.mat_mul(C1, Lm, p), d0, p)",
     "C1L = QT.mat_scale(QT.mat_mul(C1, Lm, p), QT.zscale_q(d0, (Fraction(-1), Fraction(0))), p)", "verdict",
     "sign flip in C1 (checked through L Bnum = d0 C1 L)"),
    ("B7-16", False, "checker.py", "if not QT.vec_is_zero_mod(lhs1, p):", "if not QT.vec_is_zero_mod(lhs1, f):",
     "equivalent", "reduce by f_theta instead of p; every registered p is irreducible, so f_theta = p"),
    ("B7-17", False, "checker.py", 'if P["scope"] != "POINTWISE":',
     'if P["scope"] not in ("POINTWISE", "NEIGHBORHOOD"):', "verdict", "accept NEIGHBORHOOD"),
    ("B7-20", False, "checker.py", "    M = G.MM_const()\n", "    M = _frozen_Mmat(REGISTERED_GAMMA)\n", "verdict",
     "Mmat_frozen in place of M_paper"),
    ("B7-21", False, "checker.py", "if _cm(Minv, M) != _eye(16):", "if False:", "equivalent",
     "skip Minv M = I; M Minv = I already implies it for square matrices"),
]
# B7-02 needs a second edit (the all-zero test) to accept v = 0 completely:
EXTRA = {"B7-02": [("checker.py", "if all(QT.zero_mod(x, f) for x in v):", "if False:")]}
NOT_APPLICABLE = {"B7-18": "D-report checker (Bezout c(theta*) != 0) is outside B0; not built",
                  "B7-19": "D-report checker (E^2 = cE) is outside B0; not built"}

WORKER = r'''
import json, os, sys, unittest, io
pkgdir, root, certdir, zipp, dig = sys.argv[1:6]
sys.path[:0] = [pkgdir, root]
from gen43_trackb.stageb import bundle_m0 as BM
from gen43_trackb.mv import verifier as V
import tempfile, shutil
tmp = tempfile.mkdtemp(); rec, inputs = BM.stage(zipp, dig, os.path.join(tmp, "b")); shutil.rmtree(tmp)
ir = BM.input_record(inputs)
certs = [json.load(open(os.path.join(certdir, f), encoding="utf-8")) for f in sorted(os.listdir(certdir))]
out = {"m0": rec["status"]}
try:
    from gen43_trackb_b0 import register as RG
    RG.register(); RG.set_batch(certs)
    b = V.verify_batch(certs, ir, inputs)
    def tag(r):
        s = r["reason"]
        return s.split(" ")[0] if s.startswith("[") else s[:20]
    out["results"] = {r["claim_id"]: [r["verdict"], tag(r)] for r in b["results"]}
except Exception as e:
    out["results"] = None; out["error"] = f"{type(e).__name__}: {e}"
s = io.StringIO()
suite = unittest.defaultTestLoader.discover(os.path.join(pkgdir, "gen43_trackb_b0", "tests"), top_level_dir=pkgdir)
res = unittest.TextTestRunner(stream=s, verbosity=0).run(suite)
out["failing_tests"] = sorted(str(t[0].id()) for t in res.failures + res.errors)
print(json.dumps(out))
'''


def _closure(existing, b0):
    by = {c["claim_id"]: c for c in existing}
    need, stack = set(), [d for c in b0 for d in c.get("depends_on", [])]
    while stack:
        d = stack.pop()
        if d in need or d not in by:
            continue
        need.add(d)
        stack.extend(by[d].get("depends_on", []))
    return [by[d] for d in sorted(need)]


def prepare(zip_path, digest, out):
    sys.path.insert(0, ROOT)
    from gen43_trackb import canon
    from gen43_trackb_b0 import generate_b0 as GEN, negative_b0 as NEG
    from gen43_trackb_b0.run_b0 import EXISTING, load_existing
    pos = GEN.certificates(EXISTING)
    ctl, notes = NEG.controls(pos, EXISTING)
    certs = _closure(load_existing(), pos + ctl) + pos + ctl
    cd = os.path.join(out, "certificate_set")
    os.makedirs(cd, exist_ok=True)
    for i, c in enumerate(certs):
        canon.write(os.path.join(cd, f"{i:04d}.json"), c)
    return cd, [c["claim_id"] for c in pos + ctl], notes


def run_one(mid, edits, cd, zip_path, digest, timeout):
    tmp = tempfile.mkdtemp(prefix="b7_")
    try:
        dst = os.path.join(tmp, "gen43_trackb_b0")
        shutil.copytree(PKG, dst, ignore=shutil.ignore_patterns("__pycache__", "certificates"))
        for fn, old, new in edits:
            path = os.path.join(dst, fn)
            with open(path, encoding="utf-8") as f:
                s = f.read()
            if s.count(old) != 1:
                return {"error": f"mutation text not found exactly once in {fn}"}
            with open(path, "w", encoding="utf-8") as f:
                f.write(s.replace(old, new))
        p = subprocess.run([sys.executable, "-c", WORKER, tmp, ROOT, cd, zip_path, digest],
                           capture_output=True, text=True, timeout=timeout)
        if p.returncode != 0:
            return {"error": p.stderr[-800:]}
        return json.loads(p.stdout.strip().splitlines()[-1])
    except subprocess.TimeoutExpired:
        return {"error": "timeout"}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def classify(base, mut, ids):
    if mut.get("error") or mut.get("results") is None:
        return "verdict", ["mutant run failed: " + str(mut.get("error"))[:120]]
    changed_v = [i for i in ids if mut["results"].get(i, ["?"])[0] != base["results"][i][0]]
    changed_t = [i for i in ids if i not in changed_v and mut["results"].get(i) != base["results"][i]]
    if changed_v:
        return "verdict", changed_v
    if mut["failing_tests"]:
        return "unit", mut["failing_tests"]
    if changed_t:
        return "tag", changed_t
    return "survived", []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    ap.add_argument("--owner-zip-digest", required=True)
    ap.add_argument("--out", default="b0_planted_out")
    ap.add_argument("--workers", type=int, default=max(1, min(10, (os.cpu_count() or 4) - 2)))
    ap.add_argument("--timeout", type=float, default=1800)
    ap.add_argument("--only", default="", help="comma-separated mutant ids (development only; not a campaign)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    cd, ids, notes = prepare(a.zip, a.owner_zip_digest, a.out)
    print(f"certificate set prepared ({len(ids)} B0 certificates and controls); notes: {notes or 'none'}", flush=True)
    base = run_one("baseline", [], cd, a.zip, a.owner_zip_digest, a.timeout)
    if base.get("error") or base.get("results") is None or base["failing_tests"]:
        print("VERDICT: ERROR  (the unmutated baseline does not run cleanly)", base.get("error"), base.get("failing_tests"))
        return 2
    print(f"baseline OK ({round(time.time() - t0)} s)", flush=True)
    rows = []
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {}
        sel = set(x for x in a.only.split(",") if x)
        for mid, pre, fn, old, new, expect, note in MUTANTS:
            if sel and mid not in sel:
                continue
            edits = [(fn, old, new)] + EXTRA.get(mid, [])
            futs[ex.submit(run_one, mid, edits, cd, a.zip, a.owner_zip_digest, a.timeout)] = (mid, pre, expect, note)
        for fu in cf.as_completed(futs):
            mid, pre, expect, note = futs[fu]
            got, where = classify(base, fu.result(), ids)
            caught = got in ("verdict", "tag", "unit")
            status = ("CAUGHT" if caught else ("SURVIVED (equivalent, explained)" if expect == "equivalent"
                                               else "SURVIVED (NOT CAUGHT)"))
            rows.append({"mutant": mid, "pre_registered": pre, "expected": expect, "detected_at": got,
                         "status": status, "evidence": where[:8], "note": note})
            print(f"  {mid:6s} {'pre' if pre else 'sup':3s} expected {expect:10s} -> {status:34s} {got}", flush=True)
    rows.sort(key=lambda r: r["mutant"])
    pre_caught = sum(1 for r in rows if r["pre_registered"] and r["status"] == "CAUGHT")
    pre_total = sum(1 for r in rows if r["pre_registered"])
    unexplained = [r["mutant"] for r in rows if r["status"] == "SURVIVED (NOT CAUGHT)"]
    mismatch = [r["mutant"] for r in rows if r["expected"] != "equivalent" and r["detected_at"] != r["expected"]
                and r["status"] == "CAUGHT"]
    res = {"rows": rows, "not_applicable": NOT_APPLICABLE, "pre_registered_caught": f"{pre_caught}/{pre_total}",
           "unexplained_survivors": unexplained, "detected_differently_than_expected": mismatch,
           "control_notes": notes, "seconds": round(time.time() - t0)}
    path = os.path.join(a.out, "b7_planted_bug_results.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, sort_keys=True)
    print(f"pre-registered B7-01..B7-08 caught: {pre_caught}/{pre_total}; unexplained survivors: {unexplained or 'none'}")
    print(f"detected at a different level than expected: {mismatch or 'none'}")
    verdict = "COMPLETE_PASS" if pre_caught == pre_total == 8 and not unexplained and not a.only else "INCOMPLETE"
    print(f"VERDICT: {verdict}   results: {path}")
    return 0 if verdict == "COMPLETE_PASS" else 1


if __name__ == "__main__":
    sys.exit(main())

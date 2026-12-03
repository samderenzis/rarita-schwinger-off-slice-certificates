#!/usr/bin/env python3
"""Regression tests for the two S2 fixes D-S2-16 (R3 read-back rule) and D-S2-17 (L5 early return), and a re-run of
the eight planted bugs Q-M1..Q-M8 on the fixed code. Claude-written 2026-12-02. Not part of the hashed runner.

Usage:  python tests/test_s2_fixes.py --repo <certificates repo> --out <scratch dir>
Uses only the paper's point and the two development values; no grid point is touched.
"""
import argparse
import importlib.util
import json
import os
import subprocess
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M0 = Fraction(823, 142944)
RESULTS = []


def rec(name, ok, detail):
    RESULTS.append({"test": name, "pass": bool(ok), "detail": detail})
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {json.dumps(detail, default=str)[:400]}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    repo, out = os.path.abspath(a.repo), os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    sys.path[:0] = [repo, os.path.join(repo, "B6_audit_q_free"), HERE]
    from c26 import s2zero as Z
    spec = importlib.util.spec_from_file_location("g2", os.path.join(HERE, "gen43_s2.py"))
    g2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g2)
    t0 = time.time()

    # ------------------------------------------------------------------ D-S2-16: the read-back rule (unit tests)
    paper = (Fraction(1, 3), M0)
    base = {"Ein_consistent": True, "b1": "1", "b2": "1/3", "m2": "823/142944", "q_slope": "1/3",
            "q_slope_consistent": True}
    w15 = Fraction(169, 10000)
    rb15 = dict(base, lam2=str(w15 / (6 * M0)))
    rec("T1a R3 coupling (w = 169/10000): read-back lam^2 = w/(6 m^2) is accepted",
        Z.readback_matches(rb15, paper, w15), {"lam2": rb15["lam2"]})
    rec("T1b the attempt-1 rule (lam^2 must be 1/2) would have rejected it (the cause of the R3 FAIL)",
        Fraction(rb15["lam2"]) != Fraction(1, 2), {"lam2": rb15["lam2"]})
    dev0 = (Fraction(2, 5), M0)
    w_s2 = 3 * M0
    rb_s2 = dict(base, b2="2/5", lam2="1/2")
    rec("T1c S2 point (w = 3 m^2): lam^2 = 1/2 is accepted", Z.readback_matches(rb_s2, dev0, w_s2), {})
    rec("T1d S2 point: lam^2 = 1/3 is rejected", not Z.readback_matches(dict(rb_s2, lam2="1/3"), dev0, w_s2), {})
    rec("T1e S2 point: the wrong b2 is rejected", not Z.readback_matches(dict(rb_s2, b2="1/3"), dev0, w_s2), {})
    rec("T1f S2 point: the wrong m^2 is rejected",
        not Z.readback_matches(dict(rb_s2, m2="823/95296"), dev0, w_s2), {})
    # the point-task guard: lam^2 = 1/2 is still enforced at every S2 point, independently of readback_matches
    ok_job = {"readback_ok": True, "point_readback_ok": True, "point_readback": {"lam2": "1/2"}}
    rec("T1g point guard: a job with read-backs OK and lam^2 = 1/2 passes", g2.job_readback_ok(ok_job), {})
    rec("T1h point guard: a job whose read-backs are consistent but at lam^2 = 1/3 (wrong w) is a STOP",
        not g2.job_readback_ok(dict(ok_job, point_readback={"lam2": "1/3"})), {})
    rec("T1i point guard: w read-back failed -> STOP", not g2.job_readback_ok(dict(ok_job, readback_ok=False)), {})
    rec("T1j point guard: point read-back failed -> STOP",
        not g2.job_readback_ok(dict(ok_job, point_readback_ok=False)), {})
    rec("T1k point guard: no point read-back at all -> STOP",
        not g2.job_readback_ok({"readback_ok": True}), {})

    # ------------------------------------------------------------------ jobs (real runs of the S1 job)
    class A:
        pass
    aa = A()
    aa.repo = repo
    g2.OUT = out

    def job(name, point, w, cp=None, key="t", seed=20262199, mu="test"):
        return g2.run_s1_job(aa, os.path.join(out, "jobs", name), point, w, mu, key, seed, compute_point=cp)

    # D-S2-16 integration: R3 itself (k = 15 at the paper's point)
    r, _ = g2.sub("r3", aa)
    rec("T2 R3 (S1 k = 15 through ctx_free) now PASSES, every field equal to the S1 record",
        r.get("pass") and all(r["compare"].values()), {"compare": r.get("compare"),
                                                         "point_readback_ok": r.get("point_readback_ok")})

    # D-S2-17: Q-M3 (early-return path) is caught by the read-back mismatch
    dev1 = (Fraction(1, 3), M0 * Fraction(3, 2))
    j3 = job("T3_QM3_early", dev0, 3 * dev0[1], cp=dev1)
    rec("T3 Q-M3 (reports dev 1, computes dev 2): L5 returns early, status INCONCLUSIVE, and the point read-back "
        "MISMATCH is detected",
        j3.get("l5_early_return") and j3.get("status") == "INCONCLUSIVE" and j3.get("point_readback_ok") is False
        and j3.get("readback_ok") is False,
        {"status": j3.get("status"), "early": j3.get("l5_early_return"), "read_back": j3.get("point_readback"),
         "point_readback_ok": j3.get("point_readback_ok"), "readback_ok": j3.get("readback_ok")})
    # control: the same early-return computation, honestly reported -> no false alarm
    j4 = job("T4_control_early", dev1, 3 * dev0[1])
    rec("T4 control: the same early-return computation reported correctly -> INCONCLUSIVE with read-backs OK "
        "(the INCONCLUSIVE status itself does not trigger detection, and does not hide it)",
        j4.get("l5_early_return") and j4.get("status") == "INCONCLUSIVE" and j4.get("point_readback_ok") is True
        and j4.get("readback_ok") is True,
        {"status": j4.get("status"), "point_readback_ok": j4.get("point_readback_ok"),
         "readback_ok": j4.get("readback_ok"), "w_readback": j4.get("w_readback")})
    # Q-M3 on the full L5 path (no early return): report dev 1, compute at the paper's point with the same w
    j5 = job("T5_QM3_full", dev0, 3 * dev0[1], cp=paper)
    rec("T5 Q-M3 on the full L5 path (computes at the paper's point, which completes): read-back mismatch detected",
        (not j5.get("l5_early_return")) and j5.get("point_readback_ok") is False and j5.get("readback_ok") is False,
        {"status": j5.get("status"), "read_back_b2": (j5.get("point_readback") or {}).get("b2"),
         "point_readback_ok": j5.get("point_readback_ok"), "l5check_pass": j5.get("l5check_pass")})
    rec("T5b the T5 computation itself is the C26 witness computation (digest unchanged by the fix)",
        j5.get("l5_digest") == g2.C26_DIGESTS["l5"], {"l5_digest": j5.get("l5_digest")})

    # ------------------------------------------------------------------ all eight planted bugs on the fixed code
    caught = {}
    for m in ("Q-M1", "Q-M2", "Q-M3", "Q-M4", "Q-M5", "Q-M6", "Q-M7", "Q-M8"):
        r, s = g2.sub("mutant", aa, extra=(m,))
        caught[m] = bool(r.get("caught"))
        rec(f"T6 planted bug {m} caught on the fixed code", r.get("caught"),
            {k: r.get(k) for k in ("by", "classified", "point_readback_ok", "altered_rechecked") if k in r})
    rec("T7 the seven bugs caught in attempt 1 (Q-M1, Q-M2, Q-M4..Q-M8) are still caught",
        all(caught[m] for m in ("Q-M1", "Q-M2", "Q-M4", "Q-M5", "Q-M6", "Q-M7", "Q-M8")), caught)

    summ = {"n": len(RESULTS), "passed": sum(r["pass"] for r in RESULTS), "seconds": round(time.time() - t0, 1),
            "code_hash": g2.code_hash(), "results": RESULTS}
    with open(os.path.join(out, "TEST_RESULTS.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(summ, fh, indent=1, default=str)
    print(f"\n{summ['passed']}/{summ['n']} tests passed  ({summ['seconds']} s)  code hash {summ['code_hash']}")
    sys.exit(0 if summ["passed"] == summ["n"] else 1)


if __name__ == "__main__":
    main()

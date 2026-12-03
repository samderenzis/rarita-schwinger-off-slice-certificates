#!/usr/bin/env python3
"""Controller-level integration tests for the S2 fixes D-S2-16 / D-S2-17 (ChatGPT fix review, item 1).
Claude-written 2026-12-02. Not part of the hashed runner.

Each scenario runs the REAL point task gen43_s2.t_point (R4, structure, I1-I3, R5, the job decision, the pointwise
cross-check) at a development value, in its own process, with only the job launcher wrapped:
  C1  the Q-M3 mutant job (reports dev 1, computes dev 2; L5 returns early)        -> must STOP (R5), no status
  C2  a real honest early-return job at the wrong coupling (lam^2 = 1/3)            -> must STOP (lam^2 != 1/2)
  C3  the C2 record with its read-back lam^2 set to 1/2 (SYNTHETIC: an honest early
      return at an S2 coupling)                                                    -> no STOP, INCONCLUSIVE, the
                                                                                      pointwise check ran and passed
  C4  the C3 record with point_readback_ok = False (SYNTHETIC)                      -> must STOP: INCONCLUSIVE does
                                                                                      not override a failed read-back
  C5  the C3 record without the early-return marker and l5check_pass = False
      (SYNTHETIC)                                                                  -> must STOP (independent check):
                                                                                      the bypass applies only to a
                                                                                      real early return
Usage:  python tests/test_s2_controller.py --repo <certificates repo> --out <scratch dir>
"""
import argparse
import copy
import importlib.util
import json
import os
import subprocess
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M0 = Fraction(823, 142944)
DEV0 = (Fraction(2, 5), M0)
DEV1 = (Fraction(1, 3), M0 * Fraction(3, 2))


def load_g2(repo, out):
    spec = importlib.util.spec_from_file_location("g2", os.path.join(HERE, "gen43_s2.py"))
    g2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g2)
    g2.OUT = out
    g2._paths(repo)
    from c26 import common as C
    C.setup(repo)
    return g2


def scenario(name, repo, out):
    g2 = load_g2(repo, out)
    orig = g2.run_s1_job
    recfile = os.path.join(out, "C2_job_record.json")

    class A:
        pass
    a = A()
    a.repo = repo
    if name == "C1":
        pt = DEV0
        g2.run_s1_job = lambda a_, jd, point, w, mu, key, seed, compute_point=None, timeout=7200: orig(
            a_, jd, point, w, mu, key, seed, compute_point=DEV1, timeout=timeout)
    elif name == "C2":
        pt = DEV1

        def honest_wrong_w(a_, jd, point, w, mu, key, seed, compute_point=None, timeout=7200):
            r = orig(a_, jd, point, 3 * M0, mu, key, seed, timeout=timeout)       # w = 3 m0^2: lam^2 = 1/3 at dev 2
            with open(recfile, "w", encoding="utf-8") as fh:
                json.dump(r, fh, sort_keys=True, default=str)
            return r
        g2.run_s1_job = honest_wrong_w
    else:
        pt = DEV1
        with open(recfile, encoding="utf-8") as fh:
            base = json.load(fh)
        rec = copy.deepcopy(base)
        rec["point_readback"]["lam2"] = "1/2"                      # SYNTHETIC: an honest early return at an S2 coupling
        if name == "C4":
            rec["point_readback_ok"] = False
        if name == "C5":
            rec.pop("l5_early_return", None)
            rec["l5check_pass"] = False
        g2.run_s1_job = lambda *args, **kw: copy.deepcopy(rec)
    a.extra = [g2.fs(pt[0]), g2.fs(pt[1]), "98"]
    r = g2.t_point(a)
    return {"stop": r.get("stop"), "status": r.get("status"), "why": r.get("why"),
            "pointwise_ran": "pointwise" in r, "pointwise_pass": (r.get("pointwise") or {}).get("pass"),
            "pointwise_points": (r.get("pointwise") or {}).get("n_points"),
            "job_status": (r.get("job") or {}).get("status"), "job_early": (r.get("job") or {}).get("l5_early_return"),
            "job_point_readback_ok": (r.get("job") or {}).get("point_readback_ok"),
            "job_lam2": ((r.get("job") or {}).get("point_readback") or {}).get("lam2"),
            "R4": (r.get("R4") or {}).get("outcome"), "core_status_before_job": "APPLICABLE"}


EXPECT = {
    "C1": lambda x: bool(x["stop"]) and x["stop"].startswith("R5") and x["status"] == "APPLICABLE"
    and not x["pointwise_ran"] and x["job_point_readback_ok"] is False,
    "C2": lambda x: bool(x["stop"]) and x["stop"].startswith("R5") and not x["pointwise_ran"]
    and x["job_point_readback_ok"] is True and x["job_lam2"] == "1/3",
    "C3": lambda x: x["stop"] is None and x["status"] == "INCONCLUSIVE" and x["pointwise_ran"]
    and x["pointwise_pass"] is True and bool(x["job_early"]),
    "C4": lambda x: bool(x["stop"]) and x["stop"].startswith("R5") and not x["pointwise_ran"],
    "C5": lambda x: bool(x["stop"]) and x["stop"].startswith("independent check") and not x["pointwise_ran"],
}
TEXT = {
    "C1": "Q-M3 mutant through t_point: STOP (R5 read-back), no outcome status assigned, no pointwise check",
    "C2": "honest early-return job at the wrong coupling (lam^2 = 1/3) through t_point: STOP (lam^2 != 1/2)",
    "C3": "honest early return at lam^2 = 1/2 (synthetic record) through t_point: no STOP, INCONCLUSIVE, pointwise ran and passed",
    "C4": "early return with a failed point read-back (synthetic) through t_point: STOP; INCONCLUSIVE does not override it",
    "C5": "no early-return marker and l5check failed (synthetic) through t_point: STOP; the bypass needs a real early return",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--scenario")
    a = ap.parse_args()
    repo, out = os.path.abspath(a.repo), os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    if a.scenario:
        res = scenario(a.scenario, repo, out)
        with open(os.path.join(out, f"{a.scenario}.json"), "w", encoding="utf-8") as fh:
            json.dump(res, fh, sort_keys=True, default=str)
        return
    t0 = time.time()
    results = []
    for s in ("C1", "C2", "C3", "C4", "C5"):
        p = subprocess.run([sys.executable, os.path.abspath(__file__), "--repo", repo, "--out", out, "--scenario", s],
                           capture_output=True, text=True)
        try:
            with open(os.path.join(out, f"{s}.json"), encoding="utf-8") as fh:
                x = json.load(fh)
            ok = EXPECT[s](x)
        except (OSError, ValueError, KeyError) as e:
            x, ok = {"error": str(e), "stderr": p.stderr[-1500:]}, False
        results.append({"test": s, "pass": ok, "what": TEXT[s], "observed": x})
        print(f"{'PASS' if ok else 'FAIL'}  {s}  {TEXT[s]}\n      observed: {json.dumps(x, default=str)}", flush=True)
    spec = importlib.util.spec_from_file_location("g2", os.path.join(HERE, "gen43_s2.py"))
    g2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g2)
    n = sum(r["pass"] for r in results)
    summ = {"passed": n, "n": len(results), "seconds": round(time.time() - t0, 1), "code_hash": g2.code_hash(),
            "results": results}
    with open(os.path.join(out, "CONTROLLER_TEST_RESULTS.json"), "w", encoding="utf-8") as fh:
        json.dump(summ, fh, indent=1, default=str)
    print(f"\n{n}/{len(results)} controller tests passed  ({summ['seconds']} s)  code hash {summ['code_hash']}")
    sys.exit(0 if n == len(results) else 1)


if __name__ == "__main__":
    main()

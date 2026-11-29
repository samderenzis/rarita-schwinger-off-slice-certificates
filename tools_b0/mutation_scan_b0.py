"""Automatic mutation scan of the NEW B0 code (pre-registration v2 5.7).  Supplementary; not a proof.

Why this file exists: the unchanged tools/mutation_scan.py only mutates gen43_trackb/mv/<module>.py and only runs the
Stage A/B detectors, so `--modules gen43_trackb_b0.checker,...` (package v5 section 12, command 5) cannot run as
written.  This tool imports the frozen tool's own mutation operators (sites, apply; unchanged) and applies them to
gen43_trackb_b0/checker.py and qitheta.py.  The detector for each mutant is the one used by the B7 planted bugs
(tools_b0/planted_bug_check_b0.py): the B0 synthetic unit tests plus a verification of the fixed certificate set,
compared with the unmutated baseline.  KILLED = any verdict, tag or unit-test change.  Every survivor must be
inspected; some are equivalent mutants.

Usage: python tools_b0/mutation_scan_b0.py --zip <zip> --owner-zip-digest <sha256> [--modules checker,qitheta]
       [--max-per-module N] [--workers N] [--out mutation_scan_b0]       (--list: only count the mutants)
"""
import argparse
import ast
import concurrent.futures as cf
import hashlib
import importlib.util
import json
import os
import random
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools_b0"))


def _frozen():
    spec = importlib.util.spec_from_file_location("frozen_mutation_scan", os.path.join(ROOT, "tools", "mutation_scan.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip")
    ap.add_argument("--owner-zip-digest")
    ap.add_argument("--modules", default="checker,qitheta")
    ap.add_argument("--max-per-module", type=int, default=0)
    ap.add_argument("--workers", type=int, default=max(1, min(10, (os.cpu_count() or 4) - 2)))
    ap.add_argument("--timeout", type=float, default=1800)
    ap.add_argument("--out", default="mutation_scan_b0")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    MS = _frozen()
    muts = []
    for m in [x.strip() for x in a.modules.split(",") if x.strip()]:
        with open(os.path.join(ROOT, "gen43_trackb_b0", m + ".py"), encoding="utf-8") as f:
            tree = ast.parse(f.read())
        idx = list(range(len(MS.sites(tree))))
        if a.max_per_module and len(idx) > a.max_per_module:
            seed = int(hashlib.sha256(m.encode()).hexdigest(), 16) % (10 ** 9)
            idx = sorted(random.Random(seed).sample(idx, a.max_per_module))
        for i in idx:
            src, desc = MS.apply(tree, i)
            muts.append({"id": f"{m}-{i:03d}", "module": m, "mutation": desc, "src": src})
    print(f"{len(muts)} mutants", flush=True)
    if a.list:
        return 0
    if not (a.zip and a.owner_zip_digest):
        ap.error("--zip and --owner-zip-digest are required unless --list")
    import planted_bug_check_b0 as P
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    cd, ids, _ = P.prepare(a.zip, a.owner_zip_digest, a.out)
    base = P.run_one("baseline", [], cd, a.zip, a.owner_zip_digest, a.timeout)
    if base.get("error") or base.get("results") is None or base["failing_tests"]:
        print("VERDICT: ERROR (baseline)", base.get("error"), base.get("failing_tests"))
        return 2

    def one(m):
        with open(os.path.join(ROOT, "gen43_trackb_b0", m["module"] + ".py"), encoding="utf-8") as f:
            orig = f.read()
        r = P.run_one(m["id"], [(m["module"] + ".py", orig, m["src"])], cd, a.zip, a.owner_zip_digest, a.timeout)
        got, where = P.classify(base, r, ids)
        return {"id": m["id"], "mutation": m["mutation"], "status": "SURVIVED" if got == "survived" else "KILLED",
                "detector": got, "evidence": where[:4]}

    rows = []
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for r in ex.map(one, muts):
            rows.append(r)
            print(f"  {r['id']}  {r['status']:8s} {r['detector']:8s} {r['mutation']}", flush=True)
    killed = sum(r["status"] == "KILLED" for r in rows)
    doc = {"title": "GEN43 B0 mutation scan (supplementary; survivors need inspection)", "modules": a.modules,
           "killed": killed, "total": len(rows), "survivors": [r for r in rows if r["status"] == "SURVIVED"],
           "rows": rows, "seconds": round(time.time() - t0)}
    path = os.path.join(a.out, "mutation_scan_b0.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=1, sort_keys=True)
    print(f"killed {killed}/{len(rows)}; survivors listed in {path} (inspect each; some are equivalent)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

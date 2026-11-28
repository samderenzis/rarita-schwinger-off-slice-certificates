"""GEN43 automated mutation scan of the verifier's exact-arithmetic core. Supplementary; not a proof.

Generates small automatic mutants (one at a time) in chosen modules of gen43_trackb/mv/ -- comparison flips
(< <-> <=, > <-> >=, == <-> !=), + <-> -, * -> +, and <-> or, `not` removed, min <-> max, integer constants 0 <-> 1,
True <-> False -- and runs a fast detector on each: the Stage A self-test plus the unit tests in DETECTOR_TESTS.
A mutant is KILLED if the detector fails (or times out), SURVIVED if every detector check still passes.

Survivors are not necessarily bugs in the tests: some mutants are EQUIVALENT (they do not change behaviour, e.g.
`<` vs `<=` where equality cannot occur). Each survivor must be inspected. The point is to find blind spots.

Design follows tools/planted_bug_runner.py: frozen snapshot, unmodified baseline must pass first, parallel workers,
per-mutant time limit, JSON + CSV report with sha256.

Usage (from the folder containing gen43_trackb/ and tools/):
    python tools/mutation_scan.py --modules interval,boxcheck,poly --workers 10
    python tools/mutation_scan.py --list            # only count the mutants
Options: --modules a,b  --max-per-module N (deterministic sample)  --workers N  --timeout SEC  --out DIR
"""
import argparse
import ast
import copy
import csv
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

VERSION = "1.2.0"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gen43_trackb")
DEFAULT_MODULES = ["interval", "boxcheck", "poly", "aeval", "mpoly", "linalg", "qsqrt", "numth"]
DETECTOR_TESTS = ["gen43_trackb.tests.test_stage_a", "gen43_trackb.tests.test_stage_b1",
                  "gen43_trackb.tests.test_stage_b62_properties", "gen43_trackb.tests.test_stage_b63_core",
                  # v1.1.0 (B6.5): the B6.4 literature tests and the B6.5 tests written for the owner's full-scan survivors
                  "gen43_trackb.tests.test_stage_b64_literature", "gen43_trackb.tests.test_stage_b65_mutation_gaps",
                  # v1.2.0 (B6.6): review-item tests
                  "gen43_trackb.tests.test_stage_b66_review_items"]

CMP_SWAP = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt, ast.Eq: ast.NotEq, ast.NotEq: ast.Eq}


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sites(tree):
    """Yield (index, node, kind, description) for every mutable site, in a deterministic order."""
    out = []
    for node in ast.walk(tree):
        ln = getattr(node, "lineno", None)
        if isinstance(node, ast.Compare):
            for k, op in enumerate(node.ops):
                if type(op) in CMP_SWAP:
                    out.append((node, ("cmp", k), f"L{ln}: {type(op).__name__} -> {CMP_SWAP[type(op)].__name__}"))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
            to = {ast.Add: "Sub", ast.Sub: "Add", ast.Mult: "Add"}[type(node.op)]
            out.append((node, ("binop",), f"L{ln}: {type(node.op).__name__} -> {to}"))
        elif isinstance(node, ast.BoolOp):
            out.append((node, ("boolop",), f"L{ln}: {type(node.op).__name__} -> {'Or' if isinstance(node.op, ast.And) else 'And'}"))
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            out.append((node, ("not",), f"L{ln}: `not` removed"))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("min", "max"):
            out.append((node, ("minmax",), f"L{ln}: {node.func.id} -> {'max' if node.func.id == 'min' else 'min'}"))
        elif isinstance(node, ast.Constant) and type(node.value) is int and node.value in (0, 1):
            out.append((node, ("const",), f"L{ln}: {node.value} -> {1 - node.value}"))
        elif isinstance(node, ast.Constant) and type(node.value) is bool:
            out.append((node, ("bool",), f"L{ln}: {node.value} -> {not node.value}"))
    out.sort(key=lambda s: (getattr(s[0], "lineno", 0), getattr(s[0], "col_offset", 0), s[2]))
    return out


def apply(tree, idx):
    t = copy.deepcopy(tree)
    node, kind, desc = sites(t)[idx]
    if kind[0] == "cmp":
        node.ops[kind[1]] = CMP_SWAP[type(node.ops[kind[1]])]()
    elif kind[0] == "binop":
        node.op = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Add}[type(node.op)]()
    elif kind[0] == "boolop":
        node.op = ast.Or() if isinstance(node.op, ast.And) else ast.And()
    elif kind[0] == "not":
        return _replace_not(t, node), desc
    elif kind[0] == "minmax":
        node.func.id = "max" if node.func.id == "min" else "min"
    elif kind[0] == "const":
        node.value = 1 - node.value
    elif kind[0] == "bool":
        node.value = not node.value
    return ast.unparse(t), desc


def _replace_not(tree, target):
    class R(ast.NodeTransformer):
        def visit_UnaryOp(self, n):
            self.generic_visit(n)
            return n.operand if n is target else n
    return ast.unparse(R().visit(tree))


def build(modules, max_per):
    muts = []
    for m in modules:
        p = os.path.join(PKG, "mv", m + ".py")
        with open(p, encoding="utf-8") as f:
            src = f.read()
        tree = ast.parse(src)
        idxs = list(range(len(sites(tree))))
        if max_per and len(idxs) > max_per:
            seed = int(hashlib.sha256(m.encode()).hexdigest(), 16) % (10 ** 9)     # deterministic, platform-independent
            idxs = sorted(random.Random(seed).sample(idxs, max_per))
        for i in idxs:
            muts.append({"id": f"{m}-{i:03d}", "module": m, "index": i})
    return muts


class Scan:
    def __init__(self, a, snapshot, work):
        self.a, self.snapshot, self.work = a, snapshot, work

    def detector(self, cwd):
        t = self.a.timeout
        r = subprocess.run([sys.executable, "-m", "gen43_trackb", "selftest", "--out", os.path.join(cwd, "o")], cwd=cwd,
                           capture_output=True, text=True, timeout=t)
        if r.returncode != 0:
            return "selftest", r.stdout[-300:]
        tests = [t for t in DETECTOR_TESTS if os.path.exists(os.path.join(cwd, *t.split(".")) + ".py")]
        r = subprocess.run([sys.executable, "-m", "unittest", "-q"] + tests, cwd=cwd, capture_output=True,
                           text=True, timeout=t)
        if r.returncode != 0:
            tail = [ln for ln in (r.stderr or "").splitlines() if ln.startswith(("FAIL:", "ERROR:"))][:2]
            return "unit tests", " | ".join(tail)[-300:] or (r.stderr or "")[-300:]
        return None, ""

    def baseline(self):
        wd = tempfile.mkdtemp(prefix="base_", dir=self.work)
        shutil.copytree(self.snapshot, os.path.join(wd, "gen43_trackb"))
        try:
            det, why = self.detector(wd)
        except subprocess.TimeoutExpired:
            det, why = "timeout", ""
        shutil.rmtree(wd, ignore_errors=True)
        return det is None, why

    def one(self, m):
        t0 = time.time()
        rec = dict(m)
        wd = tempfile.mkdtemp(prefix=f"m_{m['id']}_", dir=self.work)
        try:
            dst = os.path.join(wd, "gen43_trackb")
            shutil.copytree(self.snapshot, dst)
            p = os.path.join(dst, "mv", m["module"] + ".py")
            with open(p, encoding="utf-8") as f:
                tree = ast.parse(f.read())
            new_src, desc = apply(tree, m["index"])
            rec["mutation"] = desc
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write(new_src)
            try:
                det, why = self.detector(wd)
            except subprocess.TimeoutExpired:
                det, why = "timeout", f"detector exceeded {self.a.timeout} s"
            rec.update(status="KILLED" if det else "SURVIVED", detector=det, detail=why)
        except Exception as e:  # noqa: BLE001
            rec.update(status="ERROR", detector=None, detail=repr(e)[-300:])
        finally:
            rec["runtime_s"] = round(time.time() - t0, 1)
            shutil.rmtree(wd, ignore_errors=True)
        return rec


def main():
    ap = argparse.ArgumentParser(description="GEN43 automated mutation scan (supplementary)")
    ap.add_argument("--modules", default=",".join(DEFAULT_MODULES))
    ap.add_argument("--max-per-module", type=int, default=0, help="deterministic sample size per module (0 = all)")
    ap.add_argument("--workers", type=int, default=max(1, min(12, (os.cpu_count() or 4) - 2)))
    ap.add_argument("--timeout", type=float, default=300)
    ap.add_argument("--out", default="mutation_scan_out")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--ids", help="comma-separated mutant ids to run (e.g. survivors of an earlier scan); or @file.json")
    a = ap.parse_args()
    mods = [m.strip() for m in a.modules.split(",") if m.strip()]
    muts = build(mods, a.max_per_module)
    if a.ids:
        if a.ids.startswith("@"):
            with open(a.ids[1:], encoding="utf-8") as f:
                want = {r["id"] for r in json.load(f)["results"] if r["status"] != "KILLED"}
        else:
            want = set(a.ids.split(","))
        muts = [m for m in build(mods, 0) if m["id"] in want]
    by = {}
    for m in muts:
        by[m["module"]] = by.get(m["module"], 0) + 1
    print(f"GEN43 mutation scan v{VERSION}: {len(muts)} mutants " + ", ".join(f"{k} {v}" for k, v in by.items()))
    if a.list:
        return 0
    os.makedirs(a.out, exist_ok=True)
    work = tempfile.mkdtemp(prefix="gen43_mut_")
    snap = os.path.join(work, "snapshot", "gen43_trackb")
    shutil.copytree(PKG, snap, ignore=shutil.ignore_patterns("__pycache__"))
    sc = Scan(a, snap, work)
    t0 = time.time()
    ok, why = sc.baseline()
    print(f"baseline (unmodified package, detector must pass): {'PASS' if ok else 'FAIL ' + why}", flush=True)
    results = []
    if ok:
        with ThreadPoolExecutor(max_workers=a.workers) as ex:
            for r in ex.map(sc.one, muts):
                results.append(r)
                if r["status"] != "KILLED":
                    print(f"  [{r['status']}] {r['id']} {r.get('mutation', '')}", flush=True)
                if len(results) % 25 == 0:
                    print(f"  ... {len(results)}/{len(muts)} done, {sum(x['status'] == 'KILLED' for x in results)} killed, "
                          f"{int(time.time() - t0)} s", flush=True)
    killed = sum(r["status"] == "KILLED" for r in results)
    doc = {"title": "GEN43 mutation scan", "version": VERSION, "baseline_pass": ok, "modules": mods,
           "detector_tests": DETECTOR_TESTS, "killed": killed, "total": len(results),
           "score": round(killed / len(results), 4) if results else None, "wall_time_s": round(time.time() - t0, 1),
           "note": "SURVIVED mutants are blind spots OR equivalent mutants; each must be inspected.",
           "results": results}
    jp = os.path.join(a.out, "mutation_scan.json")
    with open(jp, "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=1)
    with open(os.path.join(a.out, "mutation_scan.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "module", "status", "mutation", "detector", "runtime_s", "detail"])
        for r in results:
            w.writerow([r["id"], r["module"], r["status"], r.get("mutation"), r.get("detector"), r["runtime_s"], r.get("detail")])
    shutil.rmtree(work, ignore_errors=True)
    print(f"\nmutation score: {killed}/{len(results)}" + (f" = {100 * killed / len(results):.1f} %" if results else ""))
    print(f"JSON: {os.path.abspath(jp)}\nsha256(JSON) = {sha256_file(jp)}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

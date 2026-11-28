"""GEN43 planted-bug runner (Stage A + Stage B), parallel, with JSON/CSV reports. Supplementary; not a proof.

Plants one known bug at a time in a temporary copy of gen43_trackb/, runs the matching check and records whether the
bug was caught. It tests the VERIFIER (that its checks can fail), not the physics.

    Stage A mutants: `python -m gen43_trackb selftest` must stop reporting success (fallback: all unit tests).
    Stage B mutants: `python -m gen43_trackb stageb ...` must stop printing STAGE B CHECKS ALL PASS
                     (fallback: the Stage B unit tests, for checks only a broken-object test can reach).

Design (after the owner's validator bhmap_validate_v1_7.py):
  * frozen snapshot: gen43_trackb/ is copied ONCE at start; every mutant is planted in a copy of that snapshot, so
    editing files during a run cannot contaminate it. The snapshot's manifest hash is recorded.
  * baseline: the unmodified snapshot must pass first (selftest and/or stageb). If it does not, every mutant would
    look "caught" for the wrong reason, so the run stops with verdict ERROR.
  * parallel workers (one subprocess per mutant), per-mutant time limit, heartbeat, Ctrl-C writes a partial report,
    --resume reuses CAUGHT results from an identical configuration.
  * reports: <out>/planted_bug_results.json and .csv (written atomically), sha256 of the JSON printed at the end.

Verdicts: COMPLETE_PASS (every registered mutant selected, applied and caught) | PARTIAL_PASS (every selected mutant
caught, but not all were selected) | FAIL (any NOT CAUGHT or NOT APPLIED) | ERROR (baseline failed, or any mutant ended
in ERROR / INCOMPLETE).

Usage, from the folder containing gen43_trackb/ and tools/ (Windows example):
    python tools\\planted_bug_runner.py --zip PATH\\TO\\rarita-schwinger-off-slice_github_2026-11-25_2230.zip ^
        --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --workers 10
Options: --suite A|B|all   --group B1,B6,A   --only TEXT   --workers N   --timeout SEC   --out DIR   --resume
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor

RUNNER_VERSION = "1.0.2"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gen43_trackb")
PASS_B = "STAGE B CHECKS ALL PASS"


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def tree_manifest_sha256(d):
    """sha256 over sorted 'relative/path  sha256' lines of every file (no __pycache__)."""
    lines = []
    for root, dirs, files in os.walk(d):
        dirs[:] = sorted(x for x in dirs if x != "__pycache__")
        for fn in sorted(files):
            p = os.path.join(root, fn)
            lines.append(f"{os.path.relpath(p, d).replace(os.sep, '/')}  {sha256_file(p)}")
    return hashlib.sha256("\n".join(sorted(lines)).encode("utf-8")).hexdigest(), len(lines)


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.MUTANTS


def registry():
    """All mutants with stable ids. Stage B names without a ' Bk ' tag are the B1 group."""
    out = []
    for i, (name, rel, old, new) in enumerate(_load("planted_bug_check"), 1):
        out.append({"id": f"A-{i:02d}", "suite": "A", "group": "A", "name": name, "file": rel, "old": old, "new": new})
    counters = {}
    for name, rel, old, new in _load("planted_bug_check_b"):
        g = next((f"B{k}" for k in range(2, 10) if f" B{k} " in name), "B1")
        counters[g] = counters.get(g, 0) + 1
        out.append({"id": f"{g}-{counters[g]:02d}", "suite": "B", "group": g, "name": name, "file": rel, "old": old, "new": new})
    return out


class Runner:
    def __init__(self, a, snapshot, work_root):
        self.a, self.snapshot, self.work_root = a, snapshot, work_root
        self.procs, self.lock, self.stop = {}, threading.Lock(), threading.Event()

    def _run(self, key, cmd, cwd, timeout):
        """Run a subprocess; returns (returncode or None on timeout/stop, stdout, stderr)."""
        if self.stop.is_set():
            return None, "", "stopped"
        p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                             encoding="utf-8", errors="replace")
        with self.lock:
            self.procs[key] = p
        try:
            out, err = p.communicate(timeout=timeout)
            return p.returncode, out, err
        except subprocess.TimeoutExpired:
            p.kill()
            out, err = p.communicate()
            return None, out, err + "\n[timeout]"
        finally:
            with self.lock:
                self.procs.pop(key, None)

    def kill_all(self):
        self.stop.set()
        with self.lock:
            for p in list(self.procs.values()):
                try:
                    p.kill()
                except Exception:
                    pass

    def stage_cmd(self, suite, out_dir):
        if suite == "A":
            return [sys.executable, "-m", "gen43_trackb", "selftest", "--out", out_dir]
        return [sys.executable, "-m", "gen43_trackb", "stageb", "--zip", os.path.abspath(self.a.zip),
                "--owner-zip-digest", self.a.owner_zip_digest, "--out", out_dir]

    @staticmethod
    def passed(suite, rc, out):
        return rc == 0 if suite == "A" else (rc is not None and PASS_B in out)

    def unit_cmd(self, suite):
        base = [sys.executable, "-m", "unittest", "discover", "-s", os.path.join("gen43_trackb", "tests"), "-t", "."]
        return base if suite == "A" else base + ["-p", "test_stage_b*.py"]

    def baseline(self, suites):
        res = {}
        for s in suites:
            wd = tempfile.mkdtemp(prefix=f"base{s}_", dir=self.work_root)
            shutil.copytree(self.snapshot, os.path.join(wd, "gen43_trackb"))
            t0 = time.time()
            rc, out, err = self._run(f"base{s}", self.stage_cmd(s, os.path.join(wd, "o")), wd, self.a.timeout)
            ok_pipe = self.passed(s, rc, out)
            # v1.0.2: the unit tests must ALSO pass unmodified. In v1.0.1 a unit test that already failed on the
            # baseline (Windows-only K1, B6) made every pipeline-surviving mutant look "caught by unit tests".
            urc, uout, uerr = self._run(f"base{s}u", self.unit_cmd(s), wd, self.a.timeout)
            ok_unit = urc == 0
            utail = [ln for ln in (uerr or "").splitlines() if ln.startswith(("Ran ", "OK", "FAILED", "FAIL:", "ERROR:"))]
            res[s] = {"passed": ok_pipe and ok_unit, "pipeline_passed": ok_pipe, "unit_tests_passed": ok_unit,
                      "returncode": rc, "unit_returncode": urc, "runtime_s": round(time.time() - t0, 1),
                      "stdout_tail": out[-800:], "stderr_tail": err[-400:], "unit_tail": utail[-12:]}
            shutil.rmtree(wd, ignore_errors=True)
        return res

    def one(self, m):
        t0 = time.time()
        rec = {k: m[k] for k in ("id", "suite", "group", "name", "file")}
        wd = tempfile.mkdtemp(prefix=f"mut_{m['id']}_", dir=self.work_root)
        try:
            dst = os.path.join(wd, "gen43_trackb")
            shutil.copytree(self.snapshot, dst)
            p = os.path.join(dst, *m["file"].split("/"))
            with open(p, "r", encoding="utf-8") as f:
                s = f.read()
            if s.count(m["old"]) != 1:
                rec.update(status="NOT APPLIED", detector=None, detail=f"pattern found {s.count(m['old'])} times (must be 1)")
                return rec
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write(s.replace(m["old"], m["new"], 1))
            rc, out, err = self._run(m["id"], self.stage_cmd(m["suite"], os.path.join(wd, "o")), wd, self.a.timeout)
            if self.stop.is_set():
                rec.update(status="INCOMPLETE", detector=None, detail="interrupted")
                return rec
            if rc is None:
                rec.update(status="INCOMPLETE", detector=None, detail=f"per-mutant limit {self.a.timeout} s reached (pipeline)")
                return rec
            if not self.passed(m["suite"], rc, out):
                tail = [ln for ln in out.splitlines() if ln.strip()][-3:]
                rec.update(status="CAUGHT", detector="pipeline" if m["suite"] == "B" else "selftest", detail=" | ".join(tail)[-300:])
                return rec
            rc2, out2, err2 = self._run(m["id"] + "u", self.unit_cmd(m["suite"]), wd, self.a.timeout)
            if self.stop.is_set() or rc2 is None:
                rec.update(status="INCOMPLETE", detector=None, detail="interrupted or limit reached (unit tests)")
                return rec
            if rc2 != 0:
                tail = [ln for ln in (err2 or out2).splitlines() if ln.strip()][-2:]
                failing = sorted({ln.split()[1] for ln in (err2 or "").splitlines() if ln.startswith(("FAIL:", "ERROR:"))})
                rec.update(status="CAUGHT", detector="unit tests", detail=" | ".join(tail)[-300:], failing_tests=failing[:20])
            else:
                rec.update(status="NOT CAUGHT", detector=None, detail="pipeline passed and unit tests passed")
            return rec
        except Exception as e:  # noqa: BLE001
            rec.update(status="ERROR", detector=None, detail=repr(e)[-300:])
            return rec
        finally:
            rec["runtime_s"] = round(time.time() - t0, 1)
            shutil.rmtree(wd, ignore_errors=True)


def verdict(results, selected_ids, all_ids, baseline_ok):
    st = {r["id"]: r["status"] for r in results}
    if not baseline_ok:
        v = "ERROR"
    elif any(x in ("NOT CAUGHT", "NOT APPLIED") for x in st.values()):
        v = "FAIL"
    elif any(x in ("ERROR", "INCOMPLETE") for x in st.values()) or set(selected_ids) - set(st):
        v = "ERROR"
    elif set(selected_ids) == set(all_ids):
        v = "COMPLETE_PASS"
    else:
        v = "PARTIAL_PASS"
    return {"verdict": v, "caught": sum(x == "CAUGHT" for x in st.values()), "selected": len(selected_ids),
            "registered": len(all_ids), "not_caught": sorted(i for i, x in st.items() if x == "NOT CAUGHT"),
            "not_applied": sorted(i for i, x in st.items() if x == "NOT APPLIED"),
            "unfinished": sorted(i for i, x in st.items() if x in ("ERROR", "INCOMPLETE")),
            "not_selected": sorted(set(all_ids) - set(selected_ids))}


def fmt(sec):
    sec = int(sec or 0)
    return f"{sec // 3600}h{(sec % 3600) // 60:02d}m" if sec >= 3600 else f"{sec // 60}m{sec % 60:02d}s"


def write_reports(out_dir, doc):
    jp = os.path.join(out_dir, "planted_bug_results.json")
    cp = os.path.join(out_dir, "planted_bug_results.csv")
    with open(jp + ".tmp", "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=1, ensure_ascii=False, default=str)
    os.replace(jp + ".tmp", jp)
    cols = ["id", "suite", "group", "status", "detector", "name", "file", "runtime_s", "resumed", "failing_tests", "detail"]
    with open(cp + ".tmp", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in doc["results"]:
            w.writerow([";".join(r[c]) if isinstance(r.get(c), list) else r.get(c) for c in cols])
    os.replace(cp + ".tmp", cp)
    return jp, cp


def main():
    ap = argparse.ArgumentParser(description="GEN43 planted-bug runner (parallel; JSON/CSV reports)")
    ap.add_argument("--zip", help="frozen bundle zip (needed for Stage B mutants)")
    ap.add_argument("--owner-zip-digest", help="owner-confirmed SHA-256 of the zip (needed for Stage B mutants)")
    ap.add_argument("--suite", default="all", choices=["A", "B", "all"])
    ap.add_argument("--group", help="comma-separated groups, e.g. B6,B1,A")
    ap.add_argument("--only", help="run only mutants whose name contains this text")
    ap.add_argument("--workers", type=int, default=max(1, min(12, (os.cpu_count() or 4) - 2)),
                    help="mutants run at once (default: CPUs - 2, at most 12)")
    ap.add_argument("--timeout", type=float, default=3600, help="per-mutant limit in seconds (default 3600)")
    ap.add_argument("--heartbeat", type=float, default=60, help="seconds between progress lines (default 60)")
    ap.add_argument("--out", default="planted_bug_out")
    ap.add_argument("--resume", action="store_true", help="reuse CAUGHT results from the checkpoint of an identical configuration")
    a = ap.parse_args()
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except Exception:
            pass
    reg = registry()
    all_ids = [m["id"] for m in reg]
    groups = set(a.group.split(",")) if a.group else None
    todo = [m for m in reg if (a.suite == "all" or m["suite"] == a.suite) and (groups is None or m["group"] in groups)
            and (not a.only or a.only in m["name"])]
    if not todo:
        sys.exit("no mutants selected")
    suites = sorted({m["suite"] for m in todo})
    if "B" in suites and not (a.zip and a.owner_zip_digest):
        sys.exit("Stage B mutants need --zip and --owner-zip-digest")
    if "B" in suites and not os.path.isfile(a.zip):          # v1.0.1: say so plainly (v1.0.0 reported a baseline FAIL)
        sys.exit(f"zip not found: {a.zip}  (the frozen bundle must be the .zip file itself, not an extracted folder)")
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    work_root = tempfile.mkdtemp(prefix="gen43_runner_")
    snapshot = os.path.join(work_root, "snapshot", "gen43_trackb")
    shutil.copytree(PKG, snapshot, ignore=shutil.ignore_patterns("__pycache__"))
    snap_sha, snap_n = tree_manifest_sha256(snapshot)
    fp = {"runner_sha256": sha256_file(os.path.abspath(__file__)), "package_manifest_sha256": snap_sha,
          "mutant_lists_sha256": {n: sha256_file(os.path.join(HERE, n + ".py")) for n in ("planted_bug_check", "planted_bug_check_b")},
          "zip_sha256": sha256_file(a.zip) if a.zip and os.path.exists(a.zip) else None}
    env = {"runner_version": RUNNER_VERSION, "python": sys.version, "platform": platform.platform(), "machine": platform.machine(),
           "processor": platform.processor(), "logical_cpus": os.cpu_count(), "workers": a.workers,
           "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    ck_path = os.path.join(a.out, "checkpoint.json")
    ck = {}
    if os.path.exists(ck_path):
        try:
            with open(ck_path, encoding="utf-8") as f:
                ck = json.load(f)
        except Exception:
            ck = {}
    results = []
    if a.resume and ck.get("fingerprint") == fp:
        for m in list(todo):
            r = ck.get("results", {}).get(m["id"])
            if r and r["status"] == "CAUGHT":
                results.append({**r, "resumed": True})
                todo.remove(m)
        print(f"resume: reusing {len(results)} CAUGHT results (identical runner, package, mutant lists and zip)")
    elif a.resume:
        print("resume: checkpoint missing or configuration differs; running everything")
    if ck.get("fingerprint") != fp:
        ck = {"fingerprint": fp, "results": {}}
    selected_ids = [r["id"] for r in results] + [m["id"] for m in todo]

    print(f"GEN43 planted-bug runner v{RUNNER_VERSION}: {len(todo)} mutants to run ({', '.join(sorted({m['group'] for m in todo}) or ['none'])}), "
          f"workers={a.workers}, limit per mutant={fmt(a.timeout)}")
    print(f"snapshot of gen43_trackb: {snap_n} files, manifest sha256 {snap_sha}")
    run = Runner(a, snapshot, work_root)
    print("baseline: checking that the UNMODIFIED package passes ...", flush=True)
    base = run.baseline(suites)
    for s, b in base.items():
        print(f"  baseline Stage {s}: {'PASS' if b['passed'] else 'FAIL'} ({b['runtime_s']} s; "
              f"pipeline {'pass' if b['pipeline_passed'] else 'FAIL'}, unit tests {'pass' if b['unit_tests_passed'] else 'FAIL'})")
        if not b["unit_tests_passed"]:
            for ln in b["unit_tail"]:
                print("    " + ln)
    baseline_ok = all(b["passed"] for b in base.values())
    interrupted = False
    if not baseline_ok:
        print("baseline FAILED: every mutant would look 'caught' for the wrong reason. Stopping.")
    else:
        lock = threading.Lock()

        def finish(r):
            with lock:
                results.append(r)
                ck["results"][r["id"]] = r
                try:
                    with open(ck_path + ".tmp", "w", encoding="utf-8") as f:
                        json.dump(ck, f, default=str)
                    os.replace(ck_path + ".tmp", ck_path)
                except Exception:
                    pass
                done = len(results)
                print(f"  [{r['status']:11s}] {r['id']:6s} {r['name'][:80]}  ({r.get('runtime_s')} s)  {done}/{len(selected_ids)}", flush=True)

        order = sorted(todo, key=lambda m: (m["suite"] != "B", m["group"]))   # Stage B first (slower)
        ex = ThreadPoolExecutor(max_workers=max(1, a.workers))
        futs = {ex.submit(run.one, m): m for m in order}
        last = time.time()
        try:
            pending = set(futs)
            while pending:
                done_now = [f for f in pending if f.done()]
                for f in done_now:
                    pending.discard(f)
                    finish(f.result())
                if time.time() - last >= a.heartbeat and pending:
                    last = time.time()
                    print(f"  ... {fmt(time.time() - t0)} elapsed | done {len(results)}/{len(selected_ids)} | running {len(run.procs)}", flush=True)
                time.sleep(0.3)
        except KeyboardInterrupt:
            interrupted = True
            print("\nInterrupted: stopping running mutants and writing a partial report (use --resume to continue).", flush=True)
            run.kill_all()
            for f in futs:
                f.cancel()
            got = {r["id"] for r in results}
            for f, m in futs.items():
                if m["id"] in got:
                    continue
                r = None
                if f.done() and not f.cancelled():
                    try:
                        r = f.result()
                    except Exception:
                        r = None
                finish(r or {**{k: m[k] for k in ("id", "suite", "group", "name", "file")}, "status": "INCOMPLETE",
                             "detector": None, "detail": "interrupted by user", "runtime_s": None})
        finally:
            ex.shutdown(wait=False, cancel_futures=True)
    vd = verdict(results, selected_ids, all_ids, baseline_ok)
    doc = {"title": "GEN43 planted-bug results", "verdict": vd["verdict"], "verdict_detail": vd,
           "baseline": base, "fingerprint": fp, "environment": env, "interrupted": interrupted,
           "wall_time_s": round(time.time() - t0, 1),
           "selection": {"suite": a.suite, "group": a.group, "only": a.only},
           "provenance_note": ("A CAUGHT mutant shows that one planted defect in the verifier is detected by the pipeline or the "
                               "unit tests. It tests the verifier, not the physics, and is not human review."),
           "results": sorted(results, key=lambda r: (r["suite"], r["group"], r["id"]))}
    jp, cp = write_reports(a.out, doc)
    shutil.rmtree(work_root, ignore_errors=True)
    by_group = {}
    for r in results:
        g = by_group.setdefault(r["group"], [0, 0])
        g[1] += 1
        g[0] += r["status"] == "CAUGHT"
    print("\nper group: " + ", ".join(f"{g} {c}/{n}" for g, (c, n) in sorted(by_group.items())))
    print(f"VERDICT: {vd['verdict']}   {vd['caught']}/{vd['selected']} caught   wall={fmt(doc['wall_time_s'])}")
    for k in ("not_caught", "not_applied", "unfinished"):
        if vd[k]:
            print(f"  {k}: {vd[k]}")
    if vd["not_selected"] and vd["verdict"] == "PARTIAL_PASS":
        print(f"  not selected: {len(vd['not_selected'])} mutants")
    print(f"JSON: {os.path.abspath(jp)}\nCSV : {os.path.abspath(cp)}")
    print(f"sha256(JSON) = {sha256_file(jp)}")
    return 0 if vd["verdict"] in ("COMPLETE_PASS", "PARTIAL_PASS") else 1


if __name__ == "__main__":
    sys.exit(main())

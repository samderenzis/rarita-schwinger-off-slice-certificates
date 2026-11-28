"""B6.4: planted-bug check for tests/test_stage_b64_literature.py. 12 hand-written mutants; each is planted in a temporary
copy of gen43_trackb/ + tools/ and the B6.4 test file is run. Expected: 9 KILLED, 3 SURVIVED, the survivors being
equivalent for what the tests check (w/3 bisection is still a valid subdivision; a second delta of 1e-12 gives the same
slopes; L -> -L leaves the constraint L psi = 0 unchanged).
Usage, from the folder containing gen43_trackb/ and tools/:  python tools/b64_mutation_check.py [--json OUT.json]
"""
import json, os, shutil, subprocess, sys, tempfile
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED_SURVIVORS = {"bisect at lo+w/3 (not midpoint)", "svtool: second delta = first", "L(): Gamma^{0jk} -> Gamma^{j0k}"}
MUT = [
 ("S0 Einstein term 1/2 -> 1/3", "gen43_trackb/mv/g5.py", "_c(Fraction(Ein[r], 2))", "_c(Fraction(Ein[r], 3))"),
 ("lam*c1 = i lt/16 -> /8", "gen43_trackb/mv/g5.py", "lt.scale(Fraction(1, 16))", "lt.scale(Fraction(1, 8))"),
 ("Gamma^4 sign flipped", "gen43_trackb/mv/g5.py", "_kr(S2m, S0m)]", "_cs(_kr(S2m, S0m), (Fraction(-1), F0))]"),
 ("q coupling i q/2 -> i q", "gen43_trackb/mv/g5.py", "iq2 = q.scale(I1).scale(Fraction(1, 2))", "iq2 = q.scale(I1)"),
 ("const_det ignores row-swap sign", "gen43_trackb/mv/gpoly.py", "            d = (-d[0], -d[1])\n        d = gmul", "            pass\n        d = gmul"),
 ("strict Bernstein test uses >=", "gen43_trackb/mv/boxcheck.py", "if (mn > 0) if strict else (mn >= 0):", "if mn >= 0:"),
 ("Bernstein weight inverted", "gen43_trackb/mv/mpoly.py", "Fraction(comb(I[k], J[k]), comb(degs[k], J[k]))", "Fraction(comb(degs[k], J[k]), comb(I[k], J[k]))"),
 ("bisect at lo+w/3 (not midpoint)", "gen43_trackb/mv/boxcheck.py", "    m = box[k].mid()\n", "    m = box[k].lo + (box[k].hi - box[k].lo) / 3\n"),
 ("svtool: lam for B36 off by 1e-8", "tools/g5_svscaling.py", "lam, pip = 1 + XC.q(o[\"point\"][\"tau\"]) ** 2, 0", "lam, pip = 1 + XC.q(o[\"point\"][\"tau\"]) ** 2 + mp.mpf(10) ** -8, 0"),
 ("svtool: second delta = first", "tools/g5_svscaling.py", "D1, D2 = mp.mpf(10) ** -10, mp.mpf(10) ** -15", "D1, D2 = mp.mpf(10) ** -10, mp.mpf(10) ** -12"),
 ("L(): Gamma^{0jk} -> Gamma^{j0k}", "gen43_trackb/mv/g5.py", "                G3 = g3c(0, j, k)\n                if G3 is Z4 or v[j - 1]", "                G3 = g3c(j, 0, k)\n                if G3 is Z4 or v[j - 1]"),
 ("sympy S: Einstein term 1/2 -> 1/3", "gen43_trackb/stageb/g5_model.py", "self.S = [ex(Q(1, 2) * Ein[r] * G[r]", "self.S = [ex(Q(1, 3) * Ein[r] * G[r]"),
]
rows = []
for name, f, a, b in MUT:
    d = tempfile.mkdtemp()
    shutil.copytree(os.path.join(SRC, "gen43_trackb"), os.path.join(d, "gen43_trackb"), ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(os.path.join(SRC, "tools"), os.path.join(d, "tools"), ignore=shutil.ignore_patterns("__pycache__"))
    p = os.path.join(d, f); s = open(p).read()
    assert s.count(a) == 1, (name, s.count(a))
    open(p, "w").write(s.replace(a, b))
    r = subprocess.run([sys.executable, "-m", "unittest", "gen43_trackb.tests.test_stage_b64_literature"], cwd=d, capture_output=True, text=True, timeout=900)
    last = [l for l in r.stderr.splitlines() if l.startswith(("FAILED", "OK"))]
    fails = sorted({l.split()[1] for l in r.stderr.splitlines() if l.startswith(("FAIL:", "ERROR:"))})
    print(f"{'KILLED ' if r.returncode else 'SURVIVED'} {name:38s} {last[-1] if last else ''}  {fails[:4]}")
    shutil.rmtree(d)
    rows.append({"mutant": name, "killed": bool(r.returncode), "failing_tests": fails})
ok = all(r["killed"] != (r["mutant"] in EXPECTED_SURVIVORS) for r in rows)
print(f"{sum(r['killed'] for r in rows)}/{len(rows)} killed; survivors as expected: {ok}")
if "--json" in sys.argv:
    with open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8") as f:
        json.dump({"tool": "b64-mutation-check/1.0.0", "rows": rows, "survivors_as_expected": ok}, f, indent=1)
sys.exit(0 if ok else 1)

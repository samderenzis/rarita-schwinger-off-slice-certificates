#!/usr/bin/env python3
"""gen43-s3 1.0.0: GEN43 Paper 3 stage S3 (the coupling coefficient c), under pre-registration v9
(GEN43_P3_S3_PREREGISTRATION_2026-12-01_1732.md; owner acceptance 2026-12-01 17:34 CT). Claude-written.

Stages (v9 section 7, in this order; each refuses to run until the previous one has passed):
  calib  the S1 calibration re-run (gen43_sweep.py --stage calib, S3 copy)
  zero   S3-0: regression at c = -1/3, identities, the Yhat derivation (symbolic c), the independent checker's
         rebuild, route-2 diagnostics, route-4 search, the intertwiner, X1 (the C26 witness digests through the
         parametrised engines), and the planted bugs P-M1 .. P-M8
  pilot  the feasibility pilot at the development values c = -2/7, 1/5 (development data only)
  grid   the 9 pre-registered values of c
Every per-c job and every planted bug runs in its own process (one c per process; read-back of c).

Usage:  python gen43_s3.py --repo <certificates repo> [--out <dir>] [--stage all|calib|zero|pilot|grid]
"""
import argparse
import hashlib
import json
import os
import pickle
import subprocess
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
VERSION = "gen43-s3 1.0.0 (2026-12-02)"
GRID = ["-1", "-2/3", "-1/2", "-1/3", "-1/4", "-1/6", "0", "1/3", "1"]
DEV = ["-2/7", "1/5"]
BUDGET_S = 7200          # 2 hours per c (v9 section 7)
OUT = None


def sha(b):
    return hashlib.sha256(b).hexdigest()


def code_hash():
    h = hashlib.sha256()
    files = [os.path.join(HERE, f) for f in ("gen43_s3.py", "gen43_sweep.py", "run_c26.py")]
    files += sorted(os.path.join(HERE, "c26", f) for f in os.listdir(os.path.join(HERE, "c26")) if f.endswith(".py"))
    for f in files:
        h.update(os.path.basename(f).encode())
        with open(f, "rb") as fh:
            h.update(fh.read().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def log(msg):
    print(msg, flush=True)
    with open(os.path.join(OUT, "S3_LOG.txt"), "a", encoding="utf-8", newline="\n") as fh:
        fh.write(msg + "\n")


def save(name, obj):
    p = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, sort_keys=True, indent=1, default=str)
    return p


def load(name):
    p = os.path.join(OUT, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def stop(msg):
    log(f"*** STOP: {msg}")
    save("S3_STOP.json", {"stop": msg, "time": time.strftime("%Y-%m-%d %H:%M:%S")})
    sys.exit(2)


def _paths(repo):
    sys.path[:0] = [repo, os.path.join(repo, "B6_audit_q_free"), HERE]


def sub(task, a, extra=(), timeout=BUDGET_S):
    """Run one task in its own process; returns (result dict, seconds)."""
    out = os.path.join(OUT, "tasks", task.replace("/", "_") + "".join("_" + str(x).replace("/", "_") for x in extra) + ".json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cmd = [sys.executable, os.path.abspath(__file__), "--task", task, "--repo", a.repo, "--out", OUT, "--taskout", out]
    cmd += ["--"] + [str(x) for x in extra]       # "--": values like -2/7 must not be read as options
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        with open(out + ".stdout.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(p.stdout[-20000:] + "\n--- stderr ---\n" + p.stderr[-20000:])
        with open(out, encoding="utf-8") as fh:
            r = json.load(fh)
    except subprocess.TimeoutExpired:
        r = {"status": "ERROR", "error": f"budget exceeded ({timeout} s)"}
    except (OSError, ValueError) as e:
        r = {"status": "ERROR", "error": f"no result: {e}"}
    return r, round(time.time() - t0, 1)


# =========================================================================== tasks (each in its own process)

def task_main(a):
    _paths(a.repo)
    from c26 import common as C
    C.setup(a.repo)
    t0 = time.time()
    try:
        r = TASKS[a.task](a)
    except Exception as e:                       # a task error is an ERROR, never an outcome
        import traceback
        r = {"status": "ERROR", "error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc()[-4000:]}
    r["seconds"] = round(time.time() - t0, 1)
    r["task"] = a.task
    with open(a.taskout, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(r, fh, sort_keys=True, indent=1, default=str)


def t_regression(a):
    from c26 import s3zero as Z, model_c as MC
    out = {"degree_check": Z.degree_check(), "regression_E1": Z.regression_e1(), "regression_E2": Z.regression_e2(),
           "identity_E1_symbolic_c": Z.identity_e1(Z.CSYM), "identity_E2_at_-1/3": Z.identity_e2(Fraction(-1, 3)),
           "identity_E1_at_-1/3": Z.identity_e1(Fraction(-1, 3))}
    MC.install(Fraction(-1, 3))
    out["structure_at_-1/3"] = Z.structure(compare_pinned=True)
    s = out["structure_at_-1/3"]
    ok = (out["degree_check"]["m_not_in_Q(i,sqrt3)"]
          and all(all(v.values()) for v in out["regression_E1"].values()) and all(out["regression_E2"].values())
          and all(out["identity_E1_symbolic_c"].values()) and out["identity_E2_at_-1/3"]
          and all(out["identity_E1_at_-1/3"].values())
          and s.get("Qhat_equals_pinned_B36") and s.get("g_equals_pinned_B20") and s["shape"].startswith("SAME"))
    out["pass"] = bool(ok)
    return out


def t_yhat(a):
    """Route 1 with c symbolic; checks 2(a), 2(b) and 2(c) at c = -1/3; route 2 diagnostics; route 4 search;
    the independent checker's test-function rebuild (c symbolic, two chart points)."""
    from c26 import s3zero as Z
    import sympy as sp
    rows, second, q_in = Z.yhat_equations(Z.CSYM)
    M, B0, B1 = Z.split_rows(rows)
    el = Z.eliminate(M, B0, B1)
    nz = [(k, r0, r1) for k, r0, r1 in el["residuals"] if not (Z.k_iszero(r0) and Z.k_iszero(r1))]
    roots = sorted({str(x) for r in nz for x in (Z.residual_roots(r) if Z.residual_roots(r) != "all" else ["all"])})
    kstar = nz[0] if nz else None
    out = {"unknowns": 80, "equations": len(rows), "second_derivatives_left": second, "q_appears": q_in,
           "rank_M": el["rank"], "M_pivots_all_nonzero_constants": all(p["pivot"] != ["0", "0"] for p in el["pivots"]),
           "nonzero_residual_polynomials": len(nz), "residual_roots_in_c": roots,
           "symbolic_solution_space": "EMPTY over K(c)" if nz else f"affine, dimension {80 - el['rank']}",
           "augmented_pivot": {"row": kstar[0], "r0": Z.k_json(kstar[1]), "r1": Z.k_json(kstar[2]),
                               "roots": [str(x) for x in Z.residual_roots(kstar)]} if kstar else None}
    # direct at -1/3 (separate solve)
    rows3, _, _ = Z.yhat_equations(Fraction(-1, 3))
    M3, B03, B13 = Z.split_rows(rows3)
    el3 = Z.eliminate(M3, B03, B13)
    solv3 = all(Z.k_iszero(Z.residual_at(r, Fraction(-1, 3))) for r in el3["residuals"])
    out["direct_at_-1/3_solvable"] = solv3
    out["direct_at_-1/3_dimension"] = 80 - el3["rank"] if solv3 else None
    if solv3:
        Yd = Z.y_from_solution(el3, Fraction(-1, 3))
        Fz = Z.e1_frozen("K")
        Ep = Z.e1_c(Fraction(-1, 3), "K")
        out["2a_frozen_Y_in_solution_space"] = all(Z.mat_eq(Yd[A], Fz.Y[A]) for A in range(5))
        out["2b_proposed_Y_equals_derived_at_-1/3"] = all(Z.mat_eq(Yd[A], Ep.Y[A]) for A in range(5))
        out["2c_divergence_identity_at_-1/3"] = Z.divergence_identity(Fraction(-1, 3), Yd)
    out["2b_symbolic_c"] = ("not evaluable: the derived solution space over K(c) is empty (see interpretation I-1)"
                            if nz else "see solution")
    out["route2_diagnostics"] = {"c=-1/3": Z.conj_diagnostics(Fraction(-1, 3)), "c symbolic (real)": Z.conj_diagnostics(Z.CSYM)}
    # route 4: search the frozen sources for a quadratic action
    hits = []
    for root, _, files in os.walk(a.repo):
        for f in files:
            if f.endswith((".py", ".md", ".tex", ".txt")):
                p = os.path.join(root, f)
                try:
                    txt = open(p, encoding="utf-8", errors="ignore").read().lower()
                except OSError:
                    continue
                for kw in ("lagrangian", "quadratic action", "the action", "action s ="):
                    if kw in txt:
                        hits.append([os.path.relpath(p, a.repo).replace("\\", "/"), kw])
    out["route4_action_search"] = {"hits": hits[:40], "n_hits": len(hits),
                                   "note": "keyword search of the frozen certificates repository"}
    chk, pts = Z.checker_rows(None)
    with open(os.path.join(OUT, "yhat_symbolic.pkl"), "wb") as fh:
        pickle.dump({"rows": rows, "residuals": el["residuals"], "pivots": el["pivots"]}, fh)
    with open(os.path.join(OUT, "checker_rows.pkl"), "wb") as fh:
        pickle.dump({"chk": chk, "points": pts}, fh)
    out["checker_points"] = [str(p) for p in pts]
    ok = (not second and not q_in and el["rank"] == 80 and out["M_pivots_all_nonzero_constants"] and solv3
          and out.get("2a_frozen_Y_in_solution_space") and out.get("2b_proposed_Y_equals_derived_at_-1/3")
          and out.get("2c_divergence_identity_at_-1/3"))
    out["pass"] = bool(ok)
    return out


def t_intertwiner(a):
    from c26 import s3zero as Z, model_c as MC, points as PT
    MC.install(Fraction(-1, 3))
    ctx = PT.Ctx()
    res = [Z.intertwiner(ctx, Fraction(1, 5), Fraction(1, 7)), Z.intertwiner(ctx, Fraction(1, 2), Fraction(-2, 9))]
    return {"points": [{k: v for k, v in r.items() if k != "S"} for r in res], "pass": all(r["ok"] for r in res)}


def t_x1job(a):
    """X1: the S1 witness job at c = -1/3 through the parametrised engines (gen43_sweep.py --job --c -1/3)."""
    jd = os.path.join(OUT, "x1_witness_job")
    os.makedirs(jd, exist_ok=True)
    cmd = [sys.executable, os.path.join(HERE, "gen43_sweep.py"), "--job", "--repo", a.repo, "--jobdir", jd,
           "--w", "823/47648", "--mu", "sqrt(823/47648)", "--key", "wit", "--seed", "20261201", "--c=-1/3"]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=BUDGET_S)
    with open(os.path.join(jd, "job_stdout.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(p.stdout[-20000:] + "\n--- stderr ---\n" + p.stderr[-20000:])
    with open(os.path.join(jd, "result.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    want = {"l5": "2f40409e821e209e99cfa9899a88e0789a4de5b740246d89f7261520046ec201",
            "ev": "1cc5759475b02ddb2bda3a3cf4654bc093b08070da51df238ed724fdacb2b1b0"}
    ok = (r.get("c_installed") == "-1/3" and r.get("l5_digest") == want["l5"] and r.get("evidence_digest") == want["ev"])
    return {"c_installed": r.get("c_installed"), "status": r.get("status"), "l5_digest": r.get("l5_digest"),
            "evidence_digest": r.get("evidence_digest"), "C26_l5_digest": want["l5"], "C26_evidence_digest": want["ev"],
            "digest_objects": "the canonical JSON of the job's L5 digest object (gen43_sweep.py, res['l5_digest']) and "
                              "of its evidence file, exactly as in S1", "pass": bool(ok)}


def t_mutant(a):
    """Planted bugs P-M1 .. P-M8; 'caught' means the registered check fails on the mutant."""
    from c26 import s3zero as Z, model_c as MC
    m = a.extra[0]
    if m in ("P-M1", "P-M2", "P-M3"):
        reg = Z.regression_e2(mutant=m)
        idn = Z.identity_e2(Fraction(1, 5), mutant=m)
        caught = not (all(reg.values()) and idn)
        return {"mutant": m, "regression_E2": reg, "identity_E2_at_1/5": idn, "caught": caught}
    if m == "P-M4":
        try:
            MC.install(-1 / 3)
            return {"mutant": m, "caught": False}
        except TypeError as e:
            return {"mutant": m, "caught": True, "by": str(e)}
    if m == "P-M5":
        r = percjob_body(Fraction(1, 5), mutant="P-M5")
        return {"mutant": m, "caught": r.get("readback_ok") is False, "readback": r.get("c_readback"),
                "reported": r.get("c")}
    if m == "P-M6":
        from c26 import points as PT
        MC.install(Fraction(1, 5))
        try:
            PT.Ctx()
            return {"mutant": m, "caught": False}
        except RuntimeError as e:
            return {"mutant": m, "caught": "S3 REFUSAL" in str(e), "by": str(e)}
    if m == "P-M7":
        idn = Z.identity_e1(Fraction(1, 5), mutant="P-M7")
        Fz = Z.e1_frozen("K")
        Em = Z.e1_c(Fraction(-1, 3), "K", mutant="P-M7")
        eq = all(Z.mat_eq(Em.Y[A], Fz.Y[A]) for A in range(5))      # derived Yhat(-1/3) = frozen Y (t_yhat, 2(a))
        return {"mutant": m, "identity_E1_at_1/5": idn, "proposed_Y(-1/3)_equals_derived": eq,
                "caught": (not eq) or (not idn["Y"])}
    if m == "P-M8":
        from c26 import points as PT
        MC.install(Fraction(-1, 3))
        r = Z.intertwiner(PT.Ctx(), Fraction(1, 5), Fraction(1, 7), mut="P-M8")
        return {"mutant": m, "caught": not r["ok"], "B_eq_KS": r.get("B_eq_KS")}
    raise ValueError(m)


def percjob_body(c, mutant=None):
    """One c (v9 section 4 item 1 and section 4.1)."""
    from c26 import s3zero as Z, model_c as MC
    c_run = c + Fraction(1, 10) if mutant == "P-M5" else c          # P-M5: computes at another c than reported
    MC.install(c_run)
    r = {"c": str(c)}
    xe = Z.x_evidence()
    with open(os.path.join(OUT, "evidence", f"X_c={str(c).replace('/', '_')}{'_' + mutant if mutant else ''}.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(xe, fh, sort_keys=True)
    rb, why = Z.readback_c(xe)
    r["c_readback"] = str(rb)
    r["readback_ok"] = (rb == c)
    if not r["readback_ok"]:
        r["status"] = "ERROR"
        r["stop"] = f"read-back of c gave {rb} ({why}), expected {c}"
        return r
    r["identity_E1"] = Z.identity_e1(c)
    r["identity_E2"] = Z.identity_e2(c)
    r["L_independent_of_c"] = Z.L_independent(c)
    # direct solve at c (exact, in K), separate from the symbolic one
    rows, second, q_in = Z.yhat_equations(c)
    M, B0, B1 = Z.split_rows(rows)
    el = Z.eliminate(M, B0, B1)
    solvable = all(Z.k_iszero(Z.residual_at(x, c)) for x in el["residuals"])
    r["direct"] = {"equations": len(rows), "rank_M": el["rank"], "solvable": solvable,
                   "dimension": (80 - el["rank"]) if solvable else None, "second_derivatives_left": second,
                   "q_appears": q_in}
    # 2(d): symbolic/direct consistency
    with open(os.path.join(OUT, "yhat_symbolic.pkl"), "rb") as fh:
        sy = pickle.load(fh)
    nz = [x for x in sy["residuals"] if not (Z.k_iszero(x[1]) and Z.k_iszero(x[2]))]
    piv_zero = [p for p in sy["pivots"] if p["pivot"] == ["0", "0"]]
    aug = nz[0] if nz else None
    aug_vanishes = aug is not None and Z.k_iszero(Z.residual_at(aug, c))
    valid = not piv_zero and not aug_vanishes
    sym_empty = bool(nz)
    if valid:
        agree = (sym_empty and not solvable) or ((not sym_empty) and solvable)
        r["2d"] = {"symbolic_valid_at_c": True, "symbolic": "EMPTY" if sym_empty else "solutions",
                   "direct": "solutions" if solvable else "EMPTY", "equal": agree}
        if not agree:
            r["status"] = "ERROR"
            r["stop"] = "2(d) mismatch between the symbolic and direct solution spaces"
            return r
    else:
        r["2d"] = {"symbolic_valid_at_c": False, "non_specialisable_at_c": True,
                   "why": "the augmented pivot r(c) of the symbolic elimination vanishes at this c",
                   "direct": "solutions" if solvable else "EMPTY"}
    if solvable:
        Yd = Z.y_from_solution(el, c)
        Ep = Z.e1_c(c, "K")
        r["2b_proposed_Y_equals_derived"] = all(Z.mat_eq(Yd[A], Ep.Y[A]) for A in range(5))
        r["2c_divergence_identity"] = Z.divergence_identity(c, Yd)
        if not r["2b_proposed_Y_equals_derived"]:
            r["status"] = "ERROR"
            r["stop"] = "2(b): proposed Y(c) is not the derived Yhat(c)"
            return r
        if not r["2c_divergence_identity"]:
            r["status"] = "NOT APPLICABLE"
            r["why"] = "2(c): the divergence identity's remainder is not S^rho(c) psi_rho"
        else:
            r["status"] = "APPLICABLE"
    else:
        cert = Z.certificate(el, M, B0, B1, c)
        with open(os.path.join(OUT, "checker_rows.pkl"), "rb") as fh:
            ck = pickle.load(fh)
        chk = Z.checker_compare_and_verify(rows, ck["chk"], ck["points"], c, cert)
        r["inconsistency_certificate"] = {k: v for k, v in cert.items() if k != "y_nonzero_entries"}
        r["inconsistency_certificate"]["y_support_size"] = len(cert["y_nonzero_entries"])
        with open(os.path.join(OUT, "evidence", f"certificate_c={str(c).replace('/', '_')}.json"), "w",
                  encoding="utf-8", newline="\n") as fh:
            json.dump(cert, fh, sort_keys=True)
        r["checker"] = chk
        iv = r["2d"].get("equal") is True or r["2d"].get("non_specialisable_at_c") is True
        if iv and cert["yM_zero"] and cert["yb_nonzero"] and chk["rows_match_at_points"] and chk.get("certificate_rechecked"):
            r["status"] = "NOT APPLICABLE"
            r["why"] = ("no constant-matrix divergence operator Yhat(c) of the frozen form exists (route 1 inconsistent; "
                        "certificate y M = 0, y b(c) != 0, re-verified by the checker); conditions (i)-(iv) passed")
        else:
            r["status"] = "ERROR"
            r["stop"] = "no-solution classification failed one of (i)-(iii)"
            return r
    r["structure"] = Z.structure(compare_pinned=(c == Fraction(-1, 3)))
    if not (all(r["identity_E1"].values()) and r["identity_E2"] and r["L_independent_of_c"]):
        r["status"] = "ERROR"
        r["stop"] = "identity or L-independence failed"
    return r


def t_percjob(a):
    c = Fraction(a.extra[0])
    os.makedirs(os.path.join(OUT, "evidence"), exist_ok=True)
    return percjob_body(c)


TASKS = {"regression": t_regression, "yhat": t_yhat, "intertwiner": t_intertwiner, "x1job": t_x1job,
         "mutant": t_mutant, "percjob": t_percjob}


# =========================================================================== stages

def stage_calib(a):
    log("== stage calib: the S1 calibration, re-run unchanged (S3 copy of gen43-sweep 1.0.0)")
    od = os.path.join(OUT, "s1calib")
    cmd = [sys.executable, os.path.join(HERE, "gen43_sweep.py"), "--repo", a.repo, "--out", od, "--stage", "calib",
           "--workers", str(a.workers)]
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True)
    with open(os.path.join(OUT, "s1calib_console.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(p.stdout + "\n--- stderr ---\n" + p.stderr)
    cj = None
    try:
        with open(os.path.join(od, "calib_sweep.json"), encoding="utf-8") as fh:
            cj = json.load(fh)
    except OSError:
        pass
    ok = p.returncode == 0 and cj is not None and bool(cj.get("sweep_mutants"))
    log(f"  S1 calibration: {'PASS' if ok else 'FAIL'}  ({round(time.time() - t0)} s)")
    save("s3_calib.json", {"pass": ok, "returncode": p.returncode})
    if not ok:
        stop("S1 calibration failed (X2 precondition)")


def stage_zero(a):
    if not (load("s3_calib.json") or {}).get("pass"):
        stop("zero refused: the S1 calibration has not passed")
    log("== stage zero: S3-0 (regression, identities, Yhat derivation, checker, intertwiner, X1, P-M1..P-M8)")
    res = {}
    for t in ("regression", "yhat", "intertwiner", "x1job"):
        r, s = sub(t, a)
        res[t] = r
        log(f"  {t:12s} {'PASS' if r.get('pass') else 'FAIL'}  ({s} s)")
    y = res["yhat"]
    if y.get("status") != "ERROR":
        log(f"  Yhat over K(c): {y.get('symbolic_solution_space')}; residual roots in c: {y.get('residual_roots_in_c')}; "
            f"at -1/3: solvable={y.get('direct_at_-1/3_solvable')}, dim={y.get('direct_at_-1/3_dimension')}")
    muts = {}
    for m in ("P-M1", "P-M2", "P-M3", "P-M4", "P-M5", "P-M6", "P-M7", "P-M8"):
        r, s = sub("mutant", a, extra=(m,))
        muts[m] = r
        log(f"  {m}: {'caught' if r.get('caught') else 'NOT CAUGHT'}  ({s} s)")
    res["planted_bugs"] = muts
    x1 = res["regression"].get("pass") and res["x1job"].get("pass") and res["yhat"].get("pass") and res["intertwiner"].get("pass")
    x2 = all(r.get("caught") for r in muts.values())
    res["X1"], res["X2"] = bool(x1), bool(x2)
    save("s3_zero.json", res)
    if not x1:
        stop("X1 failed (S3-0 regression / Yhat at -1/3 / intertwiner / C26 digests)")
    if not x2:
        stop("X2 failed (a planted bug P-M1..P-M8 was not caught)")
    log("  X1 PASS, X2 PASS")


def run_c(a, c):
    r, s = sub("percjob", a, extra=(c,))
    r["wall_seconds"] = s
    return r


def stage_pilot(a):
    z = load("s3_zero.json") or {}
    if not (z.get("X1") and z.get("X2")):
        stop("pilot refused: S3-0 has not passed")
    log("== stage pilot: development values c = -2/7, 1/5 (development data only, not results)")
    out = {}
    for c in DEV:
        r = run_c(a, c)
        out[c] = r
        log(f"  c = {c:5s}: {r.get('status')}  ({r['wall_seconds']} s; structure {r.get('structure', {}).get('seconds')} s)")
        if r.get("status") == "ERROR":
            stop(f"pilot ERROR at c = {c}: {r.get('stop') or r.get('error')}")
        if r["wall_seconds"] > BUDGET_S:
            stop(f"pilot budget exceeded at c = {c}")
    save("s3_pilot.json", out)


def stage_grid(a):
    if load("s3_pilot.json") is None:
        stop("grid refused: the pilot has not run")
    log("== stage grid: the 9 pre-registered values of c")
    out = {}
    for c in GRID:
        r = run_c(a, c)
        out[c] = r
        st = r.get("status")
        extra = ""
        if st == "NOT APPLICABLE":
            extra = f"  certificate y b(c) = {r.get('inconsistency_certificate', {}).get('yb')}"
        log(f"  c = {c:5s}: {st:15s} structure: {r.get('structure', {}).get('shape', '-')[:4]}  ({r['wall_seconds']} s){extra}")
        if st == "ERROR":
            save("s3_grid.json", out)
            stop(f"ERROR at c = {c}: {r.get('stop') or r.get('error')}")
        if st == "APPLICABLE" and Fraction(c) != Fraction(-1, 3):
            save("s3_grid.json", out)
            stop(f"c = {c} is APPLICABLE: the section 4 items 2-3 branch must be built before continuing (deviation D-S3-4)")
    save("s3_grid.json", out)
    dig = {c: {"status": out[c].get("status"), "direct_solvable": out[c].get("direct", {}).get("solvable"),
               "rank_M": out[c].get("direct", {}).get("rank_M"),
               "yb": out[c].get("inconsistency_certificate", {}).get("yb"),
               "Qhat_sha256": out[c].get("structure", {}).get("Qhat_sha256"),
               "g_sha256": out[c].get("structure", {}).get("g_sha256")} for c in GRID}
    gd = sha(json.dumps(dig, sort_keys=True).encode())
    summ = {"version": VERSION, "code_hash": code_hash(), "statuses": {c: out[c].get("status") for c in GRID},
            "digest_fields": dig, "grid_digest": gd}
    save("S3_SUMMARY.json", summ)
    log("  summary: " + ", ".join(f"{c}: {out[c].get('status')}" for c in GRID))
    log(f"  S3 GRID DIGEST sha256 = {gd}")


def finish():
    man = {}
    for root, _, files in os.walk(OUT):
        for f in sorted(files):
            if f == "S3_MANIFEST.json":
                continue
            p = os.path.join(root, f)
            with open(p, "rb") as fh:
                man[os.path.relpath(p, OUT).replace("\\", "/")] = sha(fh.read())
    save("S3_MANIFEST.json", {"version": VERSION, "code_hash": code_hash(), "sha256": man})


def main():
    global OUT
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out")
    ap.add_argument("--stage", default="all", choices=["calib", "zero", "pilot", "grid", "all"])
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    ap.add_argument("--task", help=argparse.SUPPRESS)
    ap.add_argument("--taskout", help=argparse.SUPPRESS)
    ap.add_argument("extra", nargs="*", help=argparse.SUPPRESS)
    a = ap.parse_args()
    a.repo = os.path.abspath(a.repo)
    OUT = os.path.abspath(a.out or os.path.join(HERE, "s3_out"))
    os.makedirs(OUT, exist_ok=True)
    if a.task:
        os.makedirs(os.path.join(OUT, "evidence"), exist_ok=True)
        return task_main(a)
    log(f"{VERSION}   code hash {code_hash()}")
    log(f"started {time.strftime('%Y-%m-%d %H:%M:%S')}   repo {os.path.basename(a.repo)}")
    stages = ["calib", "zero", "pilot", "grid"] if a.stage == "all" else [a.stage]
    for s in stages:
        {"calib": stage_calib, "zero": stage_zero, "pilot": stage_pilot, "grid": stage_grid}[s](a)
    finish()
    log(f"finished {time.strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()

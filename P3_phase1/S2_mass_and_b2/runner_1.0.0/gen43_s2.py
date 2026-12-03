#!/usr/bin/env python3
"""gen43-s2 1.0.0: GEN43 Paper 3 stage S2 (other values of m and b), under pre-registration v7
(GEN43_P3_S2_PREREGISTRATION_2026-12-02_2013.md; owner acceptance 2026-12-02 20:15 CT). Claude-written.

Stages (v7 section 7, in this order; each refuses to run until the previous one has passed):
  calib  the S1 calibration and the S3 planted bugs, re-run unchanged (gen43_s3.py --stage calib, then zero)
  zero   S2-0 at the paper's point: K self-test and degree checks, R1, R2, R3, R4/R5 and I1-I3 at the paper's
         point, and the planted bugs Q-M1 .. Q-M8 (Q-M1 .. Q-M3 at the development values)
  pilot  the two development values (development data only)
  grid   the 9 pre-registered new points
Every per-point computation runs in its own process (one point per process; the point is read back).

Usage:  python gen43_s2.py --repo <certificates repo> [--out <dir>] [--stage all|calib|zero|pilot|grid]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
VERSION = "gen43-s2 1.0.0 (2026-12-02)"
M0 = Fraction(823, 142944)
PAPER = (Fraction(1, 3), M0)
GRID = ([(b2, M0) for b2 in (Fraction(1, 5), Fraction(1, 4), Fraction(1, 2), Fraction(2, 3), Fraction(1))]
        + [(Fraction(1, 3), M0 * k) for k in (Fraction(1, 4), Fraction(1, 2), Fraction(2), Fraction(4))])
DEV = [(Fraction(2, 5), M0), (Fraction(1, 3), M0 * Fraction(3, 2))]
BUDGET_S = 7200                      # 2 hours per point (v7 section 7)
SEED0 = 20262000
PT_TAUS = [Fraction(1, 20), Fraction(1, 10), Fraction(1, 5), Fraction(3, 10), Fraction(1, 2), Fraction(7, 10),
           Fraction(9, 10), Fraction(-1, 5)]
PT_SUBSET_TAUS = [Fraction(1, 10), Fraction(1, 2)]
C26_DIGESTS = {"l5": "2f40409e821e209e99cfa9899a88e0789a4de5b740246d89f7261520046ec201",
               "ev": "1cc5759475b02ddb2bda3a3cf4654bc093b08070da51df238ed724fdacb2b1b0"}
# S1 result record for k = 15 (P3_phase1/S1_sweep/reference_outputs/jobs/k15/result.json, sha256 9cc091c7...2c9b)
S1_K15 = {"status": "COMPLETE", "label": "EXACT-GEN", "status_L5": "COMPLETE", "status_mQ2": "COMPLETE",
          "status_generation": "PASS",
          "l5_digest": "18696909e8b87862dfeea9d2616b61fd3224314fa01978ead44bca7a6f109f9f",
          "evidence_digest": "1d526ba7e49c52c54a272432bc2062ae12ce3477504aaa1464c362226ad2f407",
          "rational_candidate_points": [{"L3": "J2+3J1", "m_Q": 1, "tau": "0", "type": "J2+3J1", "valid": True}] * 4,
          "mQ2_types": [["2J2+2J1"], ["J3+3J1"]], "Y3_findings": []}
OUT = None


def fs(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def pkey(pt):
    return f"b2={fs(pt[0])}_m2={fs(pt[1])}".replace("/", "_")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def code_hash():
    h = hashlib.sha256()
    files = [os.path.join(HERE, f) for f in ("gen43_s2.py", "gen43_s3.py", "gen43_sweep.py", "run_c26.py")]
    files += sorted(os.path.join(HERE, "c26", f) for f in os.listdir(os.path.join(HERE, "c26")) if f.endswith(".py"))
    for f in files:
        h.update(os.path.basename(f).encode())
        with open(f, "rb") as fh:
            h.update(fh.read().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def log(msg):
    print(msg, flush=True)
    with open(os.path.join(OUT, "S2_LOG.txt"), "a", encoding="utf-8", newline="\n") as fh:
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
    save("S2_STOP.json", {"stop": msg, "time": time.strftime("%Y-%m-%d %H:%M:%S")})
    sys.exit(2)


def _paths(repo):
    sys.path[:0] = [repo, os.path.join(repo, "B6_audit_q_free"), HERE]


def sub(task, a, extra=(), timeout=BUDGET_S):
    out = os.path.join(OUT, "tasks", task + "".join("_" + str(x).replace("/", "_").replace(",", "_") for x in extra) + ".json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cmd = [sys.executable, os.path.abspath(__file__), "--task", task, "--repo", a.repo, "--out", OUT, "--taskout", out]
    cmd += ["--"] + [str(x) for x in extra]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        with open(out + ".stdout.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(p.stdout[-30000:] + "\n--- stderr ---\n" + p.stderr[-20000:])
        with open(out, encoding="utf-8") as fh:
            r = json.load(fh)
    except subprocess.TimeoutExpired:
        r = {"status": "ERROR", "error": f"budget exceeded ({timeout} s)"}
    except (OSError, ValueError) as e:
        r = {"status": "ERROR", "error": f"no result: {e}"}
    return r, round(time.time() - t0, 1)


def run_s1_job(a, jd, point, w, mu, key, seed, compute_point=None, timeout=BUDGET_S):
    """The S1 per-coupling job (gen43_sweep.py --job) on ctx_free at `point`."""
    os.makedirs(jd, exist_ok=True)
    cmd = [sys.executable, os.path.join(HERE, "gen43_sweep.py"), "--job", "--repo", a.repo, "--jobdir", jd,
           "--w", fs(w), "--mu", mu, "--key", key, "--seed", str(seed), "--point", f"{fs(point[0])},{fs(point[1])}"]
    if compute_point is not None:
        cmd += ["--compute-point", f"{fs(compute_point[0])},{fs(compute_point[1])}"]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        with open(os.path.join(jd, "job_stdout.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(p.stdout[-20000:] + "\n--- stderr ---\n" + p.stderr[-20000:])
        with open(os.path.join(jd, "result.json"), encoding="utf-8") as fh:
            r = json.load(fh)
    except subprocess.TimeoutExpired:
        r = {"status": "ERROR", "error": f"budget exceeded ({timeout} s)"}
    except (OSError, ValueError) as e:
        r = {"status": "ERROR", "error": f"no job result: {e}"}
    r["wall_seconds"] = round(time.time() - t0, 1)
    return r


# =========================================================================== tasks (each in its own process)

def task_main(a):
    _paths(a.repo)
    from c26 import common as C
    C.setup(a.repo)
    t0 = time.time()
    try:
        r = TASKS[a.task](a)
    except Exception as e:
        import traceback
        r = {"status": "ERROR", "error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc()[-4000:]}
    r["seconds"] = round(time.time() - t0, 1)
    r["task"] = a.task
    with open(a.taskout, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(r, fh, sort_keys=True, indent=1, default=str)


def _install(pt):
    from c26 import common as C
    C.S2_POINT = (Fraction(pt[0]), Fraction(pt[1]))
    C.W_WIT = 3 * Fraction(pt[1])
    return C.W_WIT


def t_kself(a):
    from c26.kfield import KF, self_test, squarefree_part
    out = {"self_test": self_test(KF(M0))}
    out["degree"] = {}
    for pt in [PAPER] + DEV:                         # grid points are checked in their own task (no grid quantity here)
        sf = squarefree_part(pt[1])
        out["degree"][pkey(pt)] = {"squarefree_part_of_m2": sf, "[K:Q(i)] = 4": sf not in (1, 3)}
    out["pass"] = out["self_test"]["pass"] and all(v["[K:Q(i)] = 4"] for v in out["degree"].values())
    return out


def t_r1(a):
    from c26 import ctx_free as CF
    _install(PAPER)
    s = CF.structure(*PAPER, compare_pinned=True)
    s["pass"] = bool(s.get("Qhat_equals_pinned_B36") and s.get("g_equals_pinned_B20") and s["shape"].startswith("SAME"))
    return s


def t_r2(a):
    jd = os.path.join(OUT, "jobs", "R2_witness_paper")
    r = run_s1_job(a, jd, PAPER, Fraction(823, 47648), "sqrt(823/47648)", "wit", 20261201)
    ok = r.get("l5_digest") == C26_DIGESTS["l5"] and r.get("evidence_digest") == C26_DIGESTS["ev"]
    return {"status": r.get("status"), "l5_digest": r.get("l5_digest"), "evidence_digest": r.get("evidence_digest"),
            "C26_l5_digest": C26_DIGESTS["l5"], "C26_evidence_digest": C26_DIGESTS["ev"],
            "point_readback_ok": r.get("point_readback_ok"), "readback_ok": r.get("readback_ok"),
            "digest_objects": "the canonical JSON of the job's L5 digest object (gen43_sweep.py, res['l5_digest']) and "
                              "the SHA-256 of its evidence file l5_evidence.json, exactly as in S1 and S3 X1",
            "pass": bool(ok and r.get("readback_ok"))}


def _mq2_types(r):
    return [[b.get("type") for b in m.get("branches", [])] for m in (r.get("mQ_ge2") or [])]


def t_r3(a):
    jd = os.path.join(OUT, "jobs", "R3_k15_paper")
    r = run_s1_job(a, jd, PAPER, Fraction(169, 10000), "13/100", "k15", 20262216)
    got = {k: r.get(k) for k in ("status", "label", "status_L5", "status_mQ2", "status_generation", "l5_digest",
                                 "evidence_digest", "rational_candidate_points", "Y3_findings")}
    got["mQ2_types"] = _mq2_types(r)
    cmp_ = {k: got.get(k) == v for k, v in S1_K15.items()}
    return {"got": got, "compare": cmp_, "point_readback_ok": r.get("point_readback_ok"),
            "pass": all(cmp_.values()) and bool(r.get("readback_ok"))}


def point_core(pt, at_paper=False, log_=None, i2_mut=None):
    """R4, structure, I1-I3 and R5 at one point (no job). Returns a dict with 'stop' on a STOP condition."""
    from c26 import s2zero as Z, ctx_free as CF, points as PT
    from c26.kfield import KF, KStop
    b2, m2 = pt
    w = _install(pt)
    out = {"point": {"b1": "1", "b2": fs(b2), "m2": fs(m2), "w": fs(w), "lam2": "1/2", "c": "-1/3", "pip": "1/2"}}
    try:
        KF(m2)
        out["degree_[K:Q(i)]=4"] = True
    except KStop as e:
        out["stop"] = f"R5: {e}"
        return out
    # R4
    r4a = Z.r4a(b2, m2)
    if not r4a["solvable"]:
        r4a["checker"] = Z.checker_verify(KF(m2), b2, m2, r4a["_rows"], r4a["certificate"])
        r4b = None
    else:
        r4b = Z.r4b(b2, m2, Y=r4a.get("_Y"))
        if not r4b["holds"] and r4b.get("witness"):
            r4b["witness"]["checker_nonzero"] = Z.r4b_witness_check(b2, m2, r4b["witness"], Y=r4a.get("_Y"))
    st, why = Z.classify_r4(at_paper, r4a, r4b)
    out["R4a"] = {k: v for k, v in r4a.items() if not k.startswith("_")}
    out["R4b"] = r4b
    out["R4"] = {"outcome": st, "why": why}
    if st == "STOP":
        out["stop"] = f"R4: {why}"
        return out
    # structure (always computed and recorded)
    s = CF.structure(b2, m2, compare_pinned=at_paper)
    out["structure"] = s
    same = s["shape"].startswith("SAME")
    # I1 - I3
    ctx = PT.Ctx()
    i1, e1 = Z.i1(b2, m2, w, ctx)
    out["I1"] = i1
    if not (i1["X_equal"] and i1["S_equal"] and i1["d0_equal"]):
        out["stop"] = "I1: E1 and E2 disagree"
        return out
    if same:
        out["I2"] = Z.i2(b2, m2, w, ctx, e1, log=log_, mut=i2_mut)
        if out["I2"].get("stop") or not out["I2"]["pass"]:
            out["stop"] = f"I2 failed: {out['I2'].get('stop') or out['I2'].get('failures')}"
            return out
        out["I3"] = [Z.intertwiner(ctx, w, t, th) for t, th in Z.I3_NODES]
        if not all(x["ok"] for x in out["I3"]):
            out["stop"] = "I3: intertwiner failed"
            return out
    else:
        out["I2"] = out["I3"] = "not run: the structure changed (Qhat is not the C26 quartic)"
    # R5
    rb1 = Z.readback_e1(b2, m2)
    rb2 = Z.readback_point(ctx, w)
    out["R5"] = {"E1": rb1, "E2": rb2, "E1_matches": Z.readback_e1_matches(rb1, pt),
                 "E2_matches": Z.readback_matches(rb2, pt, w)}
    if not (out["R5"]["E1_matches"] and out["R5"]["E2_matches"]):
        out["stop"] = "R5: read-back mismatch"
        return out
    # status (precedence: R4 first; then structure)
    if st == "ERROR":
        out["status"] = "ERROR"
    elif st == "NOT APPLICABLE":
        out["status"] = "NOT APPLICABLE"
        out["structure_flag"] = "SAME" if same else "CHANGED"
    elif not same:
        out["status"] = "STRUCTURE CHANGED"
    else:
        out["status"] = "APPLICABLE"
    return out


def t_paperpoint(a):
    r = point_core(PAPER, at_paper=True)
    r["pass"] = (not r.get("stop")) and r.get("status") == "APPLICABLE" and bool(r.get("structure", {}).get(
        "Qhat_equals_pinned_B36")) and bool(r.get("structure", {}).get("g_equals_pinned_B20"))
    return r


def t_mutant(a):
    """Planted bugs Q-M1 .. Q-M8; 'caught' means the registered check fails on the mutant."""
    from c26 import s2zero as Z, ctx_free as CF, points as PT, common as C
    from c26.kfield import KF
    m = a.extra[0]
    if m == "Q-M1":                                  # pinned g at a non-paper point (development value 1)
        _install(DEV[0])
        CF.MUTANT = "Q-M1"
        try:
            PT.Ctx()
            return {"mutant": m, "caught": False}
        except RuntimeError as e:
            return {"mutant": m, "caught": "S2 REFUSAL" in str(e), "by": str(e)}
    if m in ("Q-M2", "Q-M7"):                        # E1: b1 <-> b2, or m -> -m (development value 1)
        w = _install(DEV[0])
        Z.MUTANT = m
        ctx = PT.Ctx()
        i1, _ = Z.i1(DEV[0][0], DEV[0][1], w, ctx)
        rb = Z.readback_e1(*DEV[0])
        ok_i1 = i1["X_equal"] and i1["S_equal"] and i1["d0_equal"]
        ok_rb = Z.readback_e1_matches(rb, DEV[0])
        return {"mutant": m, "I1": i1, "readback_E1": rb, "caught": (not ok_i1) and (not ok_rb)}
    if m == "Q-M3":                                  # the job reports DEV[0] but computes at DEV[1]
        jd = os.path.join(OUT, "jobs", "Q-M3")
        r = run_s1_job(a, jd, DEV[0], 3 * DEV[0][1], "sqrt(3*m2)", "Q-M3", SEED0 + 99, compute_point=DEV[1])
        return {"mutant": m, "point_readback": r.get("point_readback"), "point_readback_ok": r.get("point_readback_ok"),
                "l5check_pass": r.get("l5check_pass"), "caught": r.get("point_readback_ok") is False}
    if m == "Q-M4":                                  # E1: m^2 used where m is needed (paper point)
        w = _install(PAPER)
        Z.MUTANT = m
        ctx = PT.Ctx()
        i1, _ = Z.i1(PAPER[0], PAPER[1], w, ctx)
        rb = Z.readback_e1(*PAPER)
        ok_i1 = i1["X_equal"] and i1["S_equal"] and i1["d0_equal"]
        return {"mutant": m, "I1": i1, "readback_E1": rb,
                "caught": (not ok_i1) and not Z.readback_e1_matches(rb, PAPER)}
    if m == "Q-M5":                                  # Qhat from the wrong diagonal block (paper point)
        _install(PAPER)
        CF.MUTANT = "Q-M5"
        try:
            s = CF.structure(*PAPER, compare_pinned=True)
        except Exception as e:
            return {"mutant": m, "caught": True, "by": f"{type(e).__name__}: {e}"}
        return {"mutant": m, "B09": s.get("B09_dispersion"), "Qhat_equals_pinned_B36": s.get("Qhat_equals_pinned_B36"),
                "caught": s.get("B09_dispersion", ["?"])[0] != "CERTIFIED" or not s.get("Qhat_equals_pinned_B36")}
    if m == "Q-M6":                                  # the certificate y with one entry altered (paper, c = 1/5)
        _install(PAPER)
        r = Z.r4a(*PAPER, c=Fraction(1, 5))
        good = Z.checker_verify(KF(PAPER[1]), *PAPER, r["_rows"], r["certificate"], c=Fraction(1, 5))
        bad = Z.checker_verify(KF(PAPER[1]), *PAPER, r["_rows"], r["certificate"], c=Fraction(1, 5), mutate=True)
        return {"mutant": m, "unaltered_rechecked": good["certificate_rechecked"],
                "altered_rechecked": bad["certificate_rechecked"],
                "caught": good["certificate_rechecked"] and not bad["certificate_rechecked"]}
    if m == "Q-M8":                                  # R4b failure injected as a bare false (development value 1)
        used = DEV[0]
        _install(used)
        ra = Z.r4a(*used)
        if not ra["solvable"]:                        # needs a solvable R4a; fall back to the paper's data
            used = PAPER
            _install(used)
            ra = Z.r4a(*used)
        rb = Z.r4b(*used, inject_bare_false=True)
        st, why = Z.classify_r4(False, ra, rb)        # classified as at a NEW point
        return {"mutant": m, "data_from": pkey(used), "R4a_solvable": ra["solvable"], "classified": st, "why": why,
                "caught": st == "ERROR"}
    raise ValueError(m)


def pointwise(ctx, w, job):
    """Section 4 item 3: E2 + L3 at every real crossing root at the fixed taus; E1 intertwiner at the subset."""
    from c26 import points as PT, common as C, s2zero as Z
    from c26.e2 import run_point as e2run
    l5_simple_all_j2 = (job.get("status_L5") == "COMPLETE" and not job.get("Y3_findings"))
    pts_out, bad = [], []
    subset = []
    for tau in PT_TAUS:
        cr, ex = PT.cell_crossings(ctx, w, tau)
        if cr is None:
            pts_out.append({"tau": fs(tau), "note": "g identically zero in theta"})
            continue
        for k, pt in enumerate(cr):
            ok, _l = PT.validate(ctx, pt)
            mq = PT.m_Q(ctx, pt)
            o = e2run(ctx, pt)
            ty = C.type_str(C.type_from_ranks(o["ranks_plus_r"]))
            l3_ok = o["l3"].get("applicable", True) and "pred_type" in o["l3"]
            l3 = C.type_str(sorted(o["l3"].get("pred_type", []), reverse=True)) if l3_ok else "n/a"
            rec = {"tau": fs(tau), "index": k, "p": pt["p"], "interval": pt["interval"], "valid": ok, "m_Q": mq,
                   "type_E2": ty, "L3": l3}
            if mq == 1:
                agree = ((ty == l3) if l3 != "n/a" else True) and ((ty == "J2+3J1") if l5_simple_all_j2 else True)
                rec["agrees_with_L5"] = agree
                if not (ok and agree):
                    bad.append(rec)
            pts_out.append(rec)
        if tau in PT_SUBSET_TAUS:
            if cr:
                pt = cr[0]                      # smallest root (cell_crossings orders by value)
                it = Z.intertwiner(ctx, w, tau, field_p=[Fraction(c) for c in pt["p"]],
                                   interval=[Fraction(x) for x in pt["interval"]])
                subset.append({"tau": fs(tau), "root": "smallest", **{k: v for k, v in it.items() if k != "o"},
                               "o": it.get("o")})
            else:
                subset.append({"tau": fs(tau), "note": "no real crossing root at this tau (recorded; no substitute)"})
    ok_sub = all(s.get("ok", True) for s in subset)
    return {"points": pts_out, "n_points": len([p for p in pts_out if "type_E2" in p]), "inconsistent": bad,
            "E1_subset": subset, "pass": (not bad) and ok_sub, "L5_claims_all_simple_J2+3J1": l5_simple_all_j2}


def job_readback_ok(job):
    """R5 for an S2 point job: the w and point read-backs match, and the read-back lam^2 is exactly 1/2 (D-S2-16)."""
    try:
        lam2 = Fraction((job.get("point_readback") or {}).get("lam2", "0"))
    except (ValueError, ZeroDivisionError):
        return False
    return bool(job.get("readback_ok")) and bool(job.get("point_readback_ok")) and lam2 == Fraction(1, 2)


def t_point(a):
    """One point of the pilot or the grid (section 4)."""
    from c26 import points as PT
    pt = (Fraction(a.extra[0]), Fraction(a.extra[1]))
    idx = int(a.extra[2])
    r = point_core(pt)
    if r.get("stop") or r.get("status") != "APPLICABLE":
        return r
    w = 3 * pt[1]
    jd = os.path.join(OUT, "jobs", pkey(pt))
    job = run_s1_job(a, jd, pt, w, "sqrt(3*m2)", pkey(pt), SEED0 + idx,
                     timeout=max(60, BUDGET_S - int(r.get("seconds", 0))))
    keep = ("status", "status_L5", "status_mQ2", "status_generation", "label", "l5_digest", "evidence_digest",
            "gen_audit_digest", "curve", "candidates", "rational_candidate_points", "Y3_findings", "mQ_ge2",
            "mQ_ge2_settled", "mQ_ge2_NUM_quadratic", "mQ_ge2_NUM_other", "readback_ok", "w_readback", "point_readback",
            "point_readback_ok", "l5check_pass", "l5check_fails", "generation_pass", "generation_G_failures",
            "l5_candidates_unsettled", "l5_early_return", "seconds", "wall_seconds", "error")
    r["job"] = {k: job.get(k) for k in keep if k in job}
    if job.get("status") == "ERROR":
        r["status"] = "ERROR"
        r["error"] = job.get("error")
        return r
    if not job_readback_ok(job):
        r["stop"] = "R5: the job's read-back (w, point or lam^2 = 1/2) does not match"
        return r
    early = job.get("l5_early_return")
    if early:
        r["why"] = f"L5 returned early (INCONCLUSIVE): {early}; the checker and the generation check have nothing to check"
    else:
        if not job.get("l5check_pass"):
            r["stop"] = "independent check (l5check) failed"
            return r
        if job.get("generation_pass") is False and not job.get("generation_G_failures"):
            r["stop"] = "generation check failed"
            return r
    _install(pt)
    ctx = PT.Ctx()
    r["pointwise"] = pointwise(ctx, w, job)
    if not r["pointwise"]["pass"]:
        r["stop"] = "Y6: the pointwise cross-check disagrees with L5 or an intertwiner residual is non-zero"
        return r
    r["status"] = "COMPLETE" if job.get("status") == "COMPLETE" else "INCONCLUSIVE"
    return r


TASKS = {"kself": t_kself, "r1": t_r1, "r2": t_r2, "r3": t_r3, "paperpoint": t_paperpoint, "mutant": t_mutant,
         "point": t_point}


# =========================================================================== stages

def stage_calib(a):
    log("== stage calib: the S1 calibration and the S3 planted bugs, re-run unchanged (gen43_s3.py calib + zero)")
    od = os.path.join(OUT, "s3_reference")
    ok = True
    for st in ("calib", "zero"):
        cmd = [sys.executable, os.path.join(HERE, "gen43_s3.py"), "--repo", a.repo, "--out", od, "--stage", st,
               "--workers", str(a.workers)]
        t0 = time.time()
        p = subprocess.run(cmd, capture_output=True, text=True)
        with open(os.path.join(OUT, f"s3_{st}_console.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(p.stdout + "\n--- stderr ---\n" + p.stderr)
        log(f"  gen43_s3 --stage {st}: return code {p.returncode}  ({round(time.time() - t0)} s)")
        ok &= p.returncode == 0
    z = None
    try:
        with open(os.path.join(od, "s3_zero.json"), encoding="utf-8") as fh:
            z = json.load(fh)
    except OSError:
        pass
    ok = ok and z is not None and z.get("X1") and z.get("X2")
    log(f"  S1 calibration + S3-0 (X1) + P-M1..P-M8 (X2): {'PASS' if ok else 'FAIL'}")
    save("s2_calib.json", {"pass": bool(ok), "s3_X1": (z or {}).get("X1"), "s3_X2": (z or {}).get("X2")})
    if not ok:
        stop("Y2: the S1 calibration or the S3 planted bugs did not pass")


def stage_zero(a):
    if not (load("s2_calib.json") or {}).get("pass"):
        stop("zero refused: the calibration has not passed")
    log("== stage zero: S2-0 (K self-test, R1, R2, R3, the paper's point, Q-M1..Q-M8)")
    res = {}
    for t in ("kself", "r1", "r2", "r3", "paperpoint"):
        r, s = sub(t, a)
        res[t] = r
        log(f"  {t:11s} {'PASS' if r.get('pass') else 'FAIL'}  ({s} s)")
        if r.get("stop"):
            save("s2_zero.json", res)
            stop(f"S2-0 {t}: {r['stop']}")
    muts = {}
    for m in ("Q-M1", "Q-M2", "Q-M3", "Q-M4", "Q-M5", "Q-M6", "Q-M7", "Q-M8"):
        r, s = sub("mutant", a, extra=(m,))
        muts[m] = r
        log(f"  {m}: {'caught' if r.get('caught') else 'NOT CAUGHT'}  ({s} s)")
    res["planted_bugs"] = muts
    y1 = all(res[t].get("pass") for t in ("kself", "r1", "r2", "r3", "paperpoint"))
    y2 = all(r.get("caught") for r in muts.values())
    res["Y1"], res["Y2_S2"] = bool(y1), bool(y2)
    save("s2_zero.json", res)
    if not y1:
        stop("Y1 failed (K self-test / R1 / R2 / R3 / the paper's point)")
    if not y2:
        stop("Y2 failed (a planted bug Q-M1..Q-M8 was not caught)")
    log("  Y1 PASS, Y2 (Q-M1..Q-M8) PASS")


def run_point(a, pt, idx):
    r, s = sub("point", a, extra=(fs(pt[0]), fs(pt[1]), idx))
    r["wall_seconds"] = s
    if s > BUDGET_S and r.get("status") != "ERROR":
        r["status"] = "ERROR"
        r["error"] = "budget exceeded"
    return r


def line(pt, r):
    j = r.get("job") or {}
    extra = ""
    if j:
        y3 = j.get("Y3_findings")
        mq = [[b.get("type") for b in m.get("branches", [])] for m in (j.get("mQ_ge2") or [])]
        extra = f"  L5 {j.get('status_L5')}  simple non-J2+3J1: {len(y3) if y3 is not None else '?'}  mQ>=2 types {mq}"
    return (f"  (b2, m2/m0^2) = ({fs(pt[0])}, {fs(pt[1] / M0)}): {r.get('status')}  R4 {r.get('R4', {}).get('outcome')}"
            f"  structure {str(r.get('structure', {}).get('shape', '-'))[:4]}  I2 {(r.get('I2') or {}).get('nodes_agree') if isinstance(r.get('I2'), dict) else '-'}"
            f"{extra}  ({r.get('wall_seconds')} s)")


def stage_pilot(a):
    z = load("s2_zero.json") or {}
    if not (z.get("Y1") and z.get("Y2_S2")):
        stop("pilot refused: S2-0 has not passed")
    log("== stage pilot: the development values (development data only, not results)")
    out = {}
    for i, pt in enumerate(DEV):
        r = run_point(a, pt, 90 + i)
        out[pkey(pt)] = r
        log(line(pt, r))
        if r.get("stop"):
            save("s2_pilot.json", out)
            stop(f"pilot STOP at {pkey(pt)}: {r['stop']}")
        if r.get("status") == "ERROR":
            save("s2_pilot.json", out)
            stop(f"pilot ERROR at {pkey(pt)}: {r.get('error')}")
    save("s2_pilot.json", out)


def stage_grid(a):
    if load("s2_pilot.json") is None:
        stop("grid refused: the pilot has not run")
    log("== stage grid: the 9 pre-registered new points")
    out = {}
    for i, pt in enumerate(GRID):
        r = run_point(a, pt, i)
        out[pkey(pt)] = r
        log(line(pt, r))
        save("s2_grid.json", out)
        if r.get("stop"):
            stop(f"STOP at {pkey(pt)}: {r['stop']}")
    dig = {}
    for pt in GRID:
        r = out[pkey(pt)]
        j = r.get("job") or {}
        dig[pkey(pt)] = {"status": r.get("status"), "R4": (r.get("R4") or {}).get("outcome"),
                         "structure": (r.get("structure") or {}).get("shape", "")[:4],
                         "Qhat_sha256": (r.get("structure") or {}).get("Qhat_sha256"),
                         "g_sha256": (r.get("structure") or {}).get("g_sha256"),
                         "I2_nodes_agree": (r.get("I2") or {}).get("nodes_agree") if isinstance(r.get("I2"), dict) else None,
                         "l5_digest": j.get("l5_digest"), "evidence_digest": j.get("evidence_digest"),
                         "Y3_findings": j.get("Y3_findings"),
                         "mQ2_types": [[b.get("type") for b in m.get("branches", [])] for m in (j.get("mQ_ge2") or [])]}
    gd = sha(json.dumps(dig, sort_keys=True, default=str).encode())
    save("S2_SUMMARY.json", {"version": VERSION, "code_hash": code_hash(), "digest_fields": dig, "grid_digest": gd,
                             "statuses": {k: v["status"] for k, v in dig.items()}})
    log("  summary: " + ", ".join(f"{k}: {v['status']}" for k, v in dig.items()))
    log(f"  S2 GRID DIGEST sha256 = {gd}")
    errs = [k for k, v in dig.items() if v["status"] == "ERROR"]
    if errs:
        log(f"  ERROR at {errs}: the results record cannot be finalised until each is investigated (v7 section 4.1)")


def finish():
    man = {}
    for root, _, files in os.walk(OUT):
        for f in sorted(files):
            if f == "S2_MANIFEST.json":
                continue
            p = os.path.join(root, f)
            with open(p, "rb") as fh:
                man[os.path.relpath(p, OUT).replace("\\", "/")] = sha(fh.read())
    save("S2_MANIFEST.json", {"version": VERSION, "code_hash": code_hash(), "sha256": man})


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
    OUT = os.path.abspath(a.out or os.path.join(HERE, "s2_out"))
    os.makedirs(OUT, exist_ok=True)
    if a.task:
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

"""GEN43 Paper 3: gen43_sweep.py, mode "crossing" (stage S1). Claude-written 2026-12-01 under pre-registration v3
(GEN43_P3_SWEEP_PREREGISTRATION_2026-12-01_1009.md; ChatGPT round-3 GO 10:13 CT; owner acceptance "Go ahead",
2026-12-01 10:25 CT).

Usage:
  python gen43_sweep.py --repo PATH\\TO\\rarita-schwinger-off-slice-certificates --out OUTDIR [--workers N]
                        [--stage calib|y2|grid|all]
Order (each stage refuses to start unless the previous one passed):
  calib  (1) C26 calibration rerun (run_c26.py --stage calib): 21/21 synthetic, MISSED empty, only M3 equivalent;
         (2) witness regression Y1: the job at w = 823/47648 reproduces the C26 L5 and evidence digests;
         (3) sweep-layer planted bugs S-M1 .. S-M5 (all must be caught)
  y2     the four C26 couplings (mu = 0.100, 0.130, 0.140, 0.170) + the Y2 regression check
  grid   the remaining couplings; then the summary (Y3-Y6) and the GRID DIGEST
  all    calib, y2, grid
Each coupling is one job in its own process (python gen43_sweep.py --job ...), with a 30-minute timeout.
Resumable: job results are cached under OUTDIR/jobs/<key>/, bound to (expected w, read-back w, code hash, result
hash); a cache entry that fails its hash check is never used. Stop rules: see section 7 of the pre-registration.
Only mode "crossing" exists; other modes are not implemented (their pre-registrations are not accepted).
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from c26 import common as C            # noqa: E402

VERSION = "gen43-sweep 1.0.0 (2026-12-01)"
WIT_SEED = 20261201
WIT_L5_DIGEST = "2f40409e821e209e99cfa9899a88e0789a4de5b740246d89f7261520046ec201"
WIT_EV_DIGEST = "1cc5759475b02ddb2bda3a3cf4654bc093b08070da51df238ed724fdacb2b1b0"
TIMEOUT = 1800
Y2_K = (0, 15, 20, 35)
# C26 grid point counts at the four non-witness couplings (C26 grid.json, runner 1.0.0-1.3.0, digest c9631626...):
C26_COUNTS = {"1/100": 28, "169/10000": 28, "49/2500": 24, "289/10000": 16}
OUT = None
LOGF = None


def log(msg=""):
    print(msg, flush=True)
    if LOGF:
        LOGF.write(msg + "\n")
        LOGF.flush()


def stop(msg):
    log(f"STOP: {msg}")
    sys.exit(2)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def code_hash():
    h = hashlib.sha256()
    files = [os.path.join(HERE, "gen43_sweep.py"), os.path.join(HERE, "run_c26.py")]
    files += sorted(os.path.join(HERE, "c26", f) for f in os.listdir(os.path.join(HERE, "c26")) if f.endswith(".py"))
    for f in files:
        h.update(os.path.basename(f).encode())
        with open(f, "rb") as fh:
            h.update(fh.read().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def grid():
    """The 37 pre-registered couplings, ordered by mu (witness between k = 15 and k = 16)."""
    jobs = []
    for k in range(36):
        mu = Fraction(100 + 2 * k, 1000)
        jobs.append({"key": f"k{k:02d}", "k": k, "mu": str(mu), "mu_approx": float(mu), "w": str(mu * mu)})
    jobs.append({"key": "wit", "k": None, "mu": "sqrt(823/47648)", "mu_approx": (823 / 47648) ** 0.5,
                 "w": "823/47648"})
    return sorted(jobs, key=lambda j: j["mu_approx"])


def seed_of(job):
    return WIT_SEED if job["key"] == "wit" else WIT_SEED + 1000 + job["k"]


# ======================================================================= the job (runs in its own process)

def job_main(a):
    """One coupling. Writes OUT/jobs/<key>/{l5.json, l5_evidence.json, gen_audit.json, result.json}."""
    import traceback
    jd = a.jobdir
    os.makedirs(jd, exist_ok=True)
    w = Fraction(a.w)
    res = {"key": a.key, "w_expected": str(w), "mu": a.mu, "seed": a.seed, "version": VERSION, "started": time.time()}
    try:
        _job(a, jd, w, res)
    except SystemExit:
        raise
    except Exception:
        res["status"] = "ERROR"
        res["error"] = traceback.format_exc()[-3000:]
    res["seconds"] = round(time.time() - res.pop("started"), 1)
    body = json.dumps(json.loads(json.dumps(res, default=lambda o: int(o) if type(o).__name__ == "fmpz" else str(o))), sort_keys=True, indent=1).encode()
    with open(os.path.join(jd, "result.json"), "wb") as fh:
        fh.write(body)


def _job(a, jd, w, res):
    import mpmath as mp
    C.setup(a.repo)
    if getattr(a, "c", None):                   # S3 (deviation D-S3-3): run the S1 job on the c-parametrised model
        from c26 import model_c as MC
        res["c_installed"] = str(MC.install(Fraction(a.c)))
    point = None
    if getattr(a, "point", None):               # S2 (deviation log C-5): run the S1 job on ctx_free at (b2, m2)
        point = tuple(Fraction(x) for x in a.point.split(","))
        cp = tuple(Fraction(x) for x in a.compute_point.split(",")) if getattr(a, "compute_point", None) else point
        C.S2_POINT = cp                         # Q-M3 only: the job reports `point` but computes at `cp`
        res["point_expected"] = [str(x) for x in point]
    if a.mutant == "S-M1":
        C.W_WIT = Fraction(a.mutant_w)          # planted bug S-M1: the job silently computes with another w
    else:
        C.W_WIT = w
    from c26 import points as PT, l5 as L5, l5num as L5N, sweep_mq2 as MQ, readback as RB
    from c26 import l5check as L5C, l5gen as L5G
    ctx = PT.Ctx()
    out = []
    lg = out.append
    rec = L5.run(ctx, log=lg)
    if "candidates" not in rec:                 # S2 (deviation D-S2-16): L5 returned early (INCONCLUSIVE with a reason)
        res["l5_status_engine"] = rec["status"]
        res["l5_early_return"] = rec.get("reason")
        res["curve"] = {k: rec.get(k) for k in ("g_degrees_theta_tau", "g_irreducible_over_Q", "g_equals_Qhat_r",
                                                "lc_real_roots_anywhere")}
        with open(os.path.join(jd, "l5.json"), "w", encoding="utf-8", newline="\n") as fh:
            json.dump(rec, fh, sort_keys=True, default=str)
        wr, note = RB.readback_w(ctx.g, L5.mpj(L5.build(ctx)["g"]))
        res["w_readback"] = str(wr) if wr is not None else None
        res["w_readback_note"] = note
        res["readback_ok"] = (wr == w)
        if point is not None:
            from c26 import s2zero as Z2
            rb = Z2.readback_point(ctx, w)
            res["point_readback"] = rb
            res["point_readback_ok"] = Z2.readback_matches(rb, point, w)
            res["readback_ok"] = res["readback_ok"] and res["point_readback_ok"]
        res["status_L5"] = f"INCONCLUSIVE ({rec.get('reason')})"
        res["label"] = "none"
        res["status"] = "INCONCLUSIVE"
        res["log"] = out
        return
    # NUM through the E1 model at the quadratic m_Q >= 2 points: identical to run_c26.stage_l5 (part of the L5 digest)
    import flint  # noqa: F401
    S = L5.build(ctx)
    g, r = S["g"], S["r"]
    Fmq = 2 * S["a2"] * r ** 2 + S["a1"]
    num = []
    wf = Fraction(C.W_WIT)
    for fac, _m in L5.res_tau(g, Fmq).factor()[1]:
        if fac.degree() < 2 or not L5.real_roots_in(fac):
            continue
        K = L5.KField(fac)
        D = L5.kpoly_gcd(L5.mp_to_Kpoly(g, K), L5.mp_to_Kpoly(Fmq, K), K)
        if len(D) != 3:
            continue
        mp.mp.dps = 120
        cs = [mp.mpf(int(c.p)) / int(c.q) for c in fac.coeffs()]
        roots = [z for z in mp.polyroots(list(reversed(cs)), maxsteps=500, extraprec=800)
                 if abs(mp.im(z)) < mp.mpf("1e-80") and abs(mp.re(z)) < 1]
        for tz in sorted(roots, key=lambda z: mp.re(z)):
            t = mp.re(tz)
            ev_ = lambda P: (mp.polyval([mp.mpf(int(c.p)) / int(c.q) for c in reversed(P.coeffs())], t)
                             if not P.is_zero() else mp.mpf(0))
            q0, p1 = ev_(D[0]), ev_(D[1])
            disc = p1 * p1 - 4 * q0
            if disc < 0:
                continue
            for sgn in (1, -1):
                th = (-p1 + sgn * mp.sqrt(disc)) / 2
                rs = L5N.svd_scaling(t, th, wf)
                eps = th / mp.sqrt(mp.mpf(wf.numerator) / wf.denominator)
                num.append({"tau": mp.nstr(t, 15), "theta": mp.nstr(th, 15), "eps": mp.nstr(eps, 10), **rs})
    rec["mQ_ge2_NUM_E1_model"] = num
    dig = {"status": rec["status"], "candidates": [{k: v for k, v in c.items()} for c in rec["candidates"]],
           "rational": rec["rational_candidates"],
           "mq2": [{k: v for k, v in m.items() if k not in ("note",)} for m in rec["mQ_ge2"]],
           "num_slopes": [n["slopes"][:4] for n in num]}
    res["l5_digest"] = C.sha256_obj(json.loads(json.dumps(dig, default=str)))
    with open(os.path.join(jd, "l5.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(rec, fh, sort_keys=True, default=str)
    res["curve"] = {"g_degrees_theta_tau": rec["g_degrees_theta_tau"], "g_irreducible_over_Q": rec["g_irreducible_over_Q"],
                    "g_equals_Qhat_r": rec["g_equals_Qhat_r"], "lc_real_roots_anywhere": rec["lc_real_roots_anywhere"]}
    res["l5_status_engine"] = rec["status"]
    res["candidates"] = [{"factor_degree": c["factor_degree"], "settled_by": c["settled_by"][:60],
                          "n_real_roots": len(c["real_roots_in_(-1,1)"])} for c in rec["candidates"]]
    res["rational_candidate_points"] = [{k: c[k] for k in ("tau", "m_Q", "type", "L3", "valid")}
                                        for c in rec["rational_candidates"]]
    # Y3 findings: a simple-root point (m_Q = 1) that is not J2+3J1 (in particular semisimple)
    res["Y3_findings"] = [c for c in res["rational_candidate_points"] if c["m_Q"] == 1 and c["type"] != "J2+3J1"]
    res["l5_candidates_unsettled"] = [c for c in rec["candidates"] if c["settled_by"] == "UNSETTLED"]
    res["l5_candidates_E1"] = [c for c in rec["candidates"] if c["settled_by"].startswith("excluded (E1)")]
    # m_Q >= 2: the general treatment (section 3.3)
    items, mq_ok = MQ.run(ctx, C.W_WIT, log=lg)
    res["mQ_ge2"] = items
    res["mQ_ge2_settled"] = mq_ok
    # NUM for the points not covered by the digest-NUM above (rational tau*, linear common theta)
    num2 = []
    for it in items:
        if it.get("kind") == "rational tau*":
            for p in it["points"]:
                mp.mp.dps = 60
                cs_ = [mp.mpf(Fraction(c).numerator) / Fraction(c).denominator for c in p["p"]]
                lo, hi = (mp.mpf(Fraction(x).numerator) / Fraction(x).denominator for x in p["interval"])
                if lo == hi:
                    th = lo
                else:
                    th = mp.findroot(lambda x: mp.polyval(list(reversed(cs_)), x), ((lo + hi) / 2))
                t = mp.mpf(Fraction(p["tau"]).numerator) / Fraction(p["tau"]).denominator
                rs = L5N.svd_scaling(t, th, wf)
                num2.append({"tau": p["tau"], "theta": mp.nstr(th, 15), "slopes": rs["slopes"][:5]})
        elif it.get("deg_common_theta") in (1, 2) and it.get("branches") and it["branches"][0]["theta"] != "quadratic":
            mp.mp.dps = 120
            fc = [mp.mpf(Fraction(c).numerator) / Fraction(c).denominator for c in it["factor_full"]]
            roots = [mp.re(z) for z in mp.polyroots(list(reversed(fc)), maxsteps=800, extraprec=1500)
                     if abs(mp.im(z)) < mp.mpf("1e-60") and abs(mp.re(z)) < 1]
            K = L5.KField(flint.fmpq_poly([flint.fmpq(Fraction(c).numerator, Fraction(c).denominator)
                                           for c in it["factor_full"]]))
            D = L5.kpoly_gcd(L5.mp_to_Kpoly(g, K), L5.mp_to_Kpoly(Fmq, K), K)
            for t in roots:
                ev_ = lambda P: (mp.polyval([mp.mpf(int(c.p)) / int(c.q) for c in reversed(P.coeffs())], t)
                                 if not P.is_zero() else mp.mpf(0))
                if len(D) == 2:
                    ths = [-ev_(D[0]) / ev_(D[1])]
                elif it["branches"][0]["theta"].startswith("repeated"):
                    ths = [-ev_(D[1]) / 2]
                else:
                    ths = [mp.mpf(0), -ev_(D[1])]
                for th in ths:
                    rs = L5N.svd_scaling(t, th, wf)
                    num2.append({"tau": mp.nstr(t, 15), "theta": mp.nstr(th, 15), "slopes": rs["slopes"][:5]})
    res["mQ_ge2_NUM_other"] = num2
    res["mQ_ge2_NUM_quadratic"] = [{k: n[k] for k in ("tau", "theta", "eps")} | {"slopes": n["slopes"][:5]}
                                   for n in num]
    # evidence, read-back, independent checks
    ev = L5.evidence(ctx, log=lg)
    evp = os.path.join(jd, "l5_evidence.json")
    with open(evp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(ev, fh, sort_keys=True)
    res["evidence_digest"] = C.sha256_file(evp)
    wr, note = RB.readback_w(ctx.g, ev["g"])
    res["w_readback"] = str(wr) if wr is not None else None
    res["w_readback_note"] = note
    res["readback_ok"] = (wr == w)
    if point is not None:                       # S2 R5: the point read back from the computing context's objects
        from c26 import s2zero as Z2
        rb = Z2.readback_point(ctx, w)
        res["point_readback"] = rb
        res["point_readback_ok"] = Z2.readback_matches(rb, point, w)
        res["readback_ok"] = res["readback_ok"] and res["point_readback_ok"]
    # the checker and the generation check rebuild from the EXPECTED w
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ok_chk, chk_log = L5C.main(C.REPO, evp, os.path.join(jd, "l5.json"), w=w, point=point)
    res["l5check_pass"] = bool(ok_chk)
    res["l5check_fails"] = [x for x in chk_log if "FAIL" in x]
    if a.mutant == "S-M4":
        # planted bug S-M4: one settled candidate is dropped from the settlement list before the generation check
        with open(evp) as fh:
            evm = json.load(fh)
        evm["settlements"] = evm["settlements"][1:]
        evp2 = os.path.join(jd, "l5_evidence_SM4.json")
        with open(evp2, "w") as fh:
            json.dump(evm, fh, sort_keys=True)
        evp_gen = evp2
    else:
        evp_gen = evp
    aud = {}
    with contextlib.redirect_stdout(buf):
        ok_gen, gen_lines = L5G.run(C.REPO, evp_gen, os.path.join(jd, "l5.json"), seed=a.seed, log=lambda *_: None,
                                    w=w, audit_out=aud, point=point)
    with open(os.path.join(jd, "gen_audit.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(aud, fh, sort_keys=True, default=str)
    res["gen_audit_digest"] = C.sha256_file(os.path.join(jd, "gen_audit.json"))
    res["generation_pass"] = bool(ok_gen)
    res["generation_G_failures"] = aud.get("G_failures", [])
    res["generation_leftover_ok"] = aud.get("leftover_ok")
    res["generation_lines"] = gen_lines
    # Y2 regression at the four C26 couplings: recompute the C26 grid cells and compare with L5(w)
    if a.y2:
        from c26.e2 import run_point as e2run
        pts = []
        lin_taus = {Fraction(c["tau"]) for c in rec["candidates"] if "tau" in c}
        mq_lin = set()
        for it in items:
            if it.get("kind") == "rational tau*":
                mq_lin.add(Fraction(it["factor_full"][0]) / -Fraction(it["factor_full"][1]))
        for tau in C.GRID_TAU:
            cr, _ex = PT.cell_crossings(ctx, w, tau)
            for pt in cr:
                ok, _l = PT.validate(ctx, pt)
                mq = PT.m_Q(ctx, pt)
                o = e2run(ctx, pt)
                ty = C.type_str(C.type_from_ranks(o["ranks_plus_r"]))
                pts.append({"tau": str(tau), "valid": ok, "m_Q": mq, "type": ty,
                            "tau_is_L5_rational_candidate": tau in lin_taus, "tau_is_mQ2_tau": tau in mq_lin})
        bad = [p for p in pts if not (p["valid"] and p["m_Q"] == 1 and p["type"] == "J2+3J1" and not p["tau_is_mQ2_tau"])]
        # a C26 point whose tau is an L5 rational candidate must agree with L5's own classification there
        for p in pts:
            if p["tau_is_L5_rational_candidate"]:
                l5t = {c["type"] for c in rec["rational_candidates"] if Fraction(c["tau"]) == Fraction(p["tau"])}
                if l5t != {"J2+3J1"}:
                    bad.append(p)
        res["Y2"] = {"points": len(pts), "expected_C26_count": C26_COUNTS.get(str(w)), "inconsistent": bad,
                     "pass": (not bad) and len(pts) == C26_COUNTS.get(str(w))}
    # statuses
    if rec["lc_real_roots_anywhere"]:
        res["status_L5"] = "INCONCLUSIVE (leading coefficient of g in theta has real zeros: E3 not handled)"
    elif res["l5_candidates_unsettled"]:
        res["status_L5"] = "INCONCLUSIVE (unsettled L5 candidate)"
    elif rec["status"] == "INCONCLUSIVE" and "reason" in rec:
        res["status_L5"] = f"INCONCLUSIVE ({rec['reason']})"
    else:
        res["status_L5"] = "COMPLETE"
    res["status_mQ2"] = "COMPLETE" if mq_ok else "INCONCLUSIVE (m_Q >= 2 part)"
    if res["generation_G_failures"]:
        res["status_generation"] = "INCONCLUSIVE (generation check: " + "; ".join(res["generation_G_failures"]) + ")"
    elif ok_gen:
        res["status_generation"] = "PASS"
    else:
        res["status_generation"] = "FAIL"
    res["label"] = ("EXACT-GEN" if res["status_L5"] == "COMPLETE" and res["status_generation"] == "PASS"
                    and res["l5check_pass"] else "none")
    st = [res["status_L5"], res["status_mQ2"]]
    if res["status_generation"] != "PASS":
        st.append(res["status_generation"])
    res["status"] = "COMPLETE" if all(s in ("COMPLETE", "PASS") for s in st) else "INCONCLUSIVE"
    res["log"] = out


# ======================================================================= the driver

def jobdir(job):
    return os.path.join(OUT, "jobs", job["key"])


def cache_ok(job, ch):
    jd = jobdir(job)
    try:
        with open(os.path.join(jd, "cache.json")) as fh:
            cj = json.load(fh)
        with open(os.path.join(jd, "result.json"), "rb") as fh:
            body = fh.read()
    except (OSError, ValueError):
        return None
    r = json.loads(body)
    if (cj.get("w_expected") == job["w"] and cj.get("code_hash") == ch and cj.get("result_sha256") == sha(body)
            and cj.get("w_readback") == r.get("w_readback")):
        return r
    return False


def run_job(job, a, ch, y2=False, mutant=None, mutant_w=None, sub=None):
    jd = jobdir(job) if sub is None else os.path.join(OUT, "calib_mutants", sub)
    if mutant is None:
        c = cache_ok(job, ch)
        if c:
            return c, True
    cmd = [sys.executable, os.path.abspath(__file__), "--job", "--repo", a.repo, "--jobdir", jd, "--w", job["w"],
           "--mu", job["mu"], "--key", job["key"], "--seed", str(seed_of(job))]
    if y2:
        cmd.append("--y2")
    if mutant:
        cmd += ["--mutant", mutant] + (["--mutant-w", mutant_w] if mutant_w else [])
    os.makedirs(jd, exist_ok=True)
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=TIMEOUT)
        with open(os.path.join(jd, "job_stdout.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(p.stdout[-20000:] + "\n--- stderr ---\n" + p.stderr[-20000:])
        with open(os.path.join(jd, "result.json"), "rb") as fh:
            body = fh.read()
        r = json.loads(body)
    except subprocess.TimeoutExpired:
        r = {"key": job["key"], "w_expected": job["w"], "status": "INCONCLUSIVE", "status_L5": "INCONCLUSIVE (time)",
             "seconds": round(time.time() - t0, 1)}
        body = json.dumps(r, sort_keys=True, indent=1).encode()
        with open(os.path.join(jd, "result.json"), "wb") as fh:
            fh.write(body)
    except (OSError, ValueError) as e:
        r = {"key": job["key"], "w_expected": job["w"], "status": "ERROR", "error": f"no result: {e}"}
        body = json.dumps(r, sort_keys=True, indent=1).encode()
    if mutant is None:
        with open(os.path.join(jd, "cache.json"), "w", encoding="utf-8", newline="\n") as fh:
            json.dump({"w_expected": job["w"], "w_readback": r.get("w_readback"), "code_hash": ch,
                       "result_sha256": sha(body)}, fh, sort_keys=True)
    return r, False


def job_line(job, r):
    mq = []
    for it in r.get("mQ_ge2", []):
        for b in it.get("points", []) or it.get("branches", []):
            mq.append(f"{b['type']}{'(slice)' if b.get('slice_theta_zero') else ''}")
    return (f"  mu {job['mu_approx']:.4f} w {job['w']:>13s}  {r.get('status', '?'):12s} L5 {r.get('status_L5', '?')[:12]:12s} "
            f"gen {r.get('status_generation', '?')[:4]:4s} chk {'OK' if r.get('l5check_pass') else 'NO'} "
            f"rb {'OK' if r.get('readback_ok') else 'NO'}  m_Q>=2 real pts {count_mq2(r):>3}  {sorted(set(mq))}  "
            f"({r.get('seconds', '?')} s)")


def mq2_points(r):
    """(type, L3b type, number of real points, slice?) for every real m_Q >= 2 point group with d0 != 0."""
    out = []
    for it in r.get("mQ_ge2", []):
        if it.get("kind") == "rational tau*":
            for p in it.get("points", []):
                out.append((p["type"], p["L3b"], 1, bool(p["slice_theta_zero"])))
            continue
        nreal = len(it.get("real_roots_in_(-1,1)", []))
        for b in it.get("branches", []):
            if not b.get("d0_nonzero"):
                continue
            n = 2 * sum(1 for x in it.get("disc_signs", []) if x > 0) if b["theta"] == "quadratic" else nreal
            if n:
                out.append((b["type"], b["L3b"], n, bool(b["slice_theta_zero"])))
    return out


def count_mq2(r):
    return sum(n for _t, _l, n, _s in mq2_points(r))


def hard_checks(job, r):
    """Stop-rule conditions for one coupling (section 7)."""
    bad = []
    if r.get("status") == "ERROR":
        bad.append("engine error: " + str(r.get("error", ""))[-400:])
        return bad
    if r.get("status_L5", "").startswith("INCONCLUSIVE (time)"):
        return bad
    if not r.get("readback_ok"):
        bad.append(f"read-back w mismatch: expected {r.get('w_expected')}, read back {r.get('w_readback')}")
    if r.get("status_L5") == "COMPLETE" and not r.get("l5check_pass"):
        bad.append(f"independent checker failed: {r.get('l5check_fails')}")
    if r.get("status_generation") == "FAIL":
        bad.append("independent generation check failed (leftover candidate or extra-point mismatch)")
    return bad


def stage_calib(a, ch, jobs):
    log("== CALIB (1): C26 calibration rerun (run_c26.py --stage calib)")
    cdir = os.path.join(OUT, "c26_calib")
    p = subprocess.run([sys.executable, os.path.join(HERE, "run_c26.py"), "--repo", a.repo, "--out", cdir,
                        "--stage", "calib"], capture_output=True, text=True, timeout=3600)
    try:
        with open(os.path.join(cdir, "calib.json")) as fh:
            cj = json.load(fh)
    except (OSError, ValueError):
        log(p.stdout[-3000:] + p.stderr[-3000:])
        stop("C26 calibration did not produce calib.json")
    ok1 = (cj["synthetic_pass"] == 21 and cj["mutants_missed"] == [] and cj["mutants_equivalent"] == ["M3"]
           and cj["mutants_not_applicable"] == [] and cj["mutants_caught"] == 13 and cj["PASS"])
    log(f"  synthetic {cj['synthetic_pass']}/21; planted bugs: 14 defined, equivalent {cj['mutants_equivalent']}, "
        f"caught {cj['mutants_caught']}/13 applicable, missed {cj['mutants_missed']}")
    if not ok1:
        stop("C26 calibration rerun failed")
    log("  C26 CALIBRATION PASS")
    log("== CALIB (2): witness regression Y1")
    wit = next(j for j in jobs if j["key"] == "wit")
    r, cached = run_job(wit, a, ch)
    log(job_line(wit, r) + ("  [cached]" if cached else ""))
    log(f"  L5 digest       {r.get('l5_digest')}  (C26: {WIT_L5_DIGEST})")
    log(f"  evidence digest {r.get('evidence_digest')}  (C26: {WIT_EV_DIGEST})")
    if hard_checks(wit, r):
        stop(f"witness: {hard_checks(wit, r)}")
    if r.get("l5_digest") != WIT_L5_DIGEST or r.get("evidence_digest") != WIT_EV_DIGEST:
        stop("Y1 FAILED: witness digests not reproduced (code drift)")
    if r.get("status") != "COMPLETE" or r.get("label") != "EXACT-GEN":
        stop("witness not COMPLETE / EXACT-GEN")
    log("  Y1 PASS (both C26 digests reproduced; witness COMPLETE, EXACT-GEN)")
    log("== CALIB (3): sweep-layer planted bugs S-M1 .. S-M5")
    caught = {}
    # S-M1: the job for k = 15 (mu = 0.130) silently computes with the witness w
    j15 = next(j for j in jobs if j["key"] == "k15")
    rm, _ = run_job(j15, a, ch, mutant="S-M1", mutant_w="823/47648", sub="S-M1")
    hc = hard_checks(j15, rm)
    caught["S-M1"] = (not rm.get("readback_ok")) and (not rm.get("l5check_pass")) and bool(hc)
    log(f"  S-M1 (wrong w used): read-back {rm.get('w_readback')} vs expected {rm.get('w_expected')}, checker "
        f"{'FAIL' if not rm.get('l5check_pass') else 'pass'} -> {'CAUGHT' if caught['S-M1'] else 'MISSED'}")
    # S-M2: a cached result is tampered with
    jd = jobdir(wit)
    with open(os.path.join(jd, "result.json"), "rb") as fh:
        orig = fh.read()
    tampered = orig.replace(b'"J3+3J1"', b'"J2+4J1"', 1)
    if tampered == orig:
        tampered = orig + b" "
    with open(os.path.join(jd, "result.json"), "wb") as fh:
        fh.write(tampered)
    caught["S-M2"] = cache_ok(wit, ch) is False
    with open(os.path.join(jd, "result.json"), "wb") as fh:
        fh.write(orig)
    caught["S-M2"] &= bool(cache_ok(wit, ch))
    log(f"  S-M2 (cached result tampered): cache check rejects it, untampered accepted -> "
        f"{'CAUGHT' if caught['S-M2'] else 'MISSED'}")
    # S-M3: a coupling is skipped
    fake = {j["key"]: {"status": "COMPLETE"} for j in jobs if j["key"] != "k07"}
    caught["S-M3"] = not completeness(jobs, fake)[0]
    log(f"  S-M3 (coupling skipped): completeness check {completeness(jobs, fake)[1]} -> "
        f"{'CAUGHT' if caught['S-M3'] else 'MISSED'}")
    # S-M4: a settled candidate dropped before the generation check (witness)
    rm4, _ = run_job(wit, a, ch, mutant="S-M4", sub="S-M4")
    caught["S-M4"] = rm4.get("status_generation") == "FAIL" and rm4.get("generation_leftover_ok") is False
    log(f"  S-M4 (settled candidate dropped): generation check {rm4.get('status_generation')} -> "
        f"{'CAUGHT' if caught['S-M4'] else 'MISSED'}")
    # S-M5: an INCONCLUSIVE coupling reported as COMPLETE by a faulty summary
    results = {wit["key"]: r, "k15": dict(rm, status="INCONCLUSIVE")}
    bad_summary = {"COMPLETE": [k for k in results], "INCONCLUSIVE": [], "ERROR": []}
    caught["S-M5"] = not summary_consistent(results, bad_summary)
    log(f"  S-M5 (INCONCLUSIVE reported as COMPLETE): summary consistency check -> "
        f"{'CAUGHT' if caught['S-M5'] else 'MISSED'}")
    save("calib_sweep.json", {"c26_calib": cj, "witness": {k: r.get(k) for k in ("l5_digest", "evidence_digest",
                                                                                 "status", "label")},
                              "sweep_mutants": caught})
    if not all(caught.values()):
        stop(f"sweep-layer planted bug MISSED: {[k for k, v in caught.items() if not v]}")
    log("CALIB PASS (C26 calibration, Y1, S-M1..S-M5 all caught)")


def completeness(jobs, results):
    missing = [j["key"] for j in jobs if j["key"] not in results]
    return (not missing and len(results) == len(jobs)), f"{len(results)}/{len(jobs)} reported, missing {missing}"


def classify_status(r):
    s = r.get("status")
    return s if s in ("COMPLETE", "INCONCLUSIVE", "ERROR") else "ERROR"


def summary_consistent(results, summ):
    """Independent recount of the per-coupling statuses against a summary."""
    re_ = {"COMPLETE": [], "INCONCLUSIVE": [], "ERROR": []}
    for k, r in results.items():
        re_[classify_status(r)].append(k)
    return all(sorted(re_[x]) == sorted(summ.get(x, [])) for x in re_)


def save(name, obj):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, sort_keys=True, indent=1, default=str)


def run_many(jobs, a, ch, y2=False):
    results = {}
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(run_job, j, a, ch, y2): j for j in jobs}
        for f in futs:
            pass
        from concurrent.futures import as_completed
        for f in as_completed(futs):
            j = futs[f]
            r, cached = f.result()
            results[j["key"]] = r
            log(job_line(j, r) + ("  [cached]" if cached else ""))
            hc = hard_checks(j, r)
            if hc:
                log(f"  STOP condition at {j['key']}: {hc}")
                ex.shutdown(wait=False, cancel_futures=True)
                stop(f"{j['key']}: {hc}")
    return results


def stage_y2(a, ch, jobs):
    if not (load("calib_sweep.json") or {}).get("sweep_mutants"):
        stop("y2 refused: calibration has not passed")
    log("== Y2: the four C26 couplings (mu = 0.100, 0.130, 0.140, 0.170) + regression against the C26 grid")
    sel = [j for j in jobs if j["k"] in Y2_K]
    res = run_many(sel, a, ch, y2=True)
    ok = True
    for j in sel:
        y = res[j["key"]].get("Y2", {})
        log(f"  Y2 {j['key']} w {j['w']}: {y.get('points')} C26 points recomputed (C26 count {y.get('expected_C26_count')}), "
            f"inconsistent {len(y.get('inconsistent', []))} -> {'PASS' if y.get('pass') else 'FAIL'}")
        ok &= bool(y.get("pass"))
    save("y2.json", {j["key"]: res[j["key"]].get("Y2") for j in sel})
    if not ok:
        stop("Y2 FAILED")
    log("Y2 PASS")


def load(name):
    try:
        with open(os.path.join(OUT, name)) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def stage_grid(a, ch, jobs):
    if not (load("calib_sweep.json") or {}).get("sweep_mutants") or load("y2.json") is None:
        stop("grid refused: calibration / Y2 have not passed")
    log("== GRID: all 37 couplings (cached jobs are reused after their hash check)")
    y2keys = {j["key"] for j in jobs if j["k"] in Y2_K}
    results = {}
    rest = [j for j in jobs if j["key"] not in y2keys]
    results.update(run_many([j for j in jobs if j["key"] in y2keys], a, ch, y2=True))
    results.update(run_many(rest, a, ch))
    okc, msg = completeness(jobs, results)
    log(f"  completeness: {msg}")
    if not okc:
        stop("grid incomplete")
    summarise(jobs, results)


def summarise(jobs, results):
    summ = {"COMPLETE": [], "INCONCLUSIVE": [], "ERROR": []}
    for j in jobs:
        summ[classify_status(results[j["key"]])].append(j["key"])
    if not summary_consistent(results, summ):
        stop("summary inconsistent with per-coupling statuses")
    log("== SUMMARY")
    log(f"  COMPLETE {len(summ['COMPLETE'])}, INCONCLUSIVE {len(summ['INCONCLUSIVE'])}, ERROR {len(summ['ERROR'])}")
    for k in summ["INCONCLUSIVE"] + summ["ERROR"]:
        r = results[k]
        log(f"    {k}: {r.get('status_L5')} | {r.get('status_mQ2')} | {r.get('status_generation')}")
    table = []
    for j in jobs:
        r = results[j["key"]]
        off, sl = [], []
        for typ, l3b, n, is_slice in mq2_points(r):
            (sl if is_slice else off).append((typ, l3b, n))
        table.append({"key": j["key"], "mu": j["mu"], "mu_approx": round(j["mu_approx"], 6), "w": j["w"],
                      "status": r.get("status"), "status_L5": r.get("status_L5"), "status_mQ2": r.get("status_mQ2"),
                      "status_generation": r.get("status_generation"), "label": r.get("label"),
                      "g_irreducible": (r.get("curve") or {}).get("g_irreducible_over_Q"),
                      "Y3_findings": r.get("Y3_findings"), "mQ2_real_points_total": count_mq2(r),
                      "off_slice": off, "slice": sl,
                      "l5_digest": r.get("l5_digest"), "evidence_digest": r.get("evidence_digest"),
                      "gen_audit_digest": r.get("gen_audit_digest"), "w_readback": r.get("w_readback")})
    # Y3
    y3 = [(t["key"], t["Y3_findings"]) for t in table if t["Y3_findings"]]
    log(f"  Y3 (no semisimple simple-root point; L5 COMPLETE): COMPLETE-L5 at "
        f"{sum(1 for t in table if t['status_L5'] == 'COMPLETE')}/37; findings {y3 if y3 else 'none'}")
    # Y4
    y4 = [(t["key"], ty) for t in table if t["status_mQ2"] == "COMPLETE" for ty, _l, _n in t["off_slice"]
          if ty != "J3+3J1"]
    log(f"  Y4 (off-slice m_Q>=2 points are J3+3J1): findings {y4 if y4 else 'none'}")
    # Y5 / Y6 per coupling
    log("  Y5/Y6 per coupling (exact counts at sampled couplings only):")
    for t in table:
        offn = sum(n for _t, _l, n in t["off_slice"])
        sln = sum(n for _t, _l, n in t["slice"])
        log(f"    mu {t['mu_approx']:.4f}  {t['status']:12s} off-slice m_Q>=2 points {offn:>3} "
            f"{sorted(set(x[0] for x in t['off_slice']))}  slice points {sln} {sorted(set(x[0] for x in t['slice']))}")
        t["off_slice_count"], t["slice_count"] = offn, sln
    br = []
    for t0, t1 in zip(table, table[1:]):
        if t0["status_mQ2"] == "COMPLETE" and t1["status_mQ2"] == "COMPLETE":
            for nm in ("off_slice_count", "slice_count"):
                if t0[nm] != t1[nm]:
                    br.append({"what": nm, "between_mu": [t0["mu"], t1["mu"]], "counts": [t0[nm], t1[nm]]})
    log(f"  Y5/Y6 observed changes between adjacent sampled couplings (brackets; observed changes only): "
        f"{len(br)}")
    for b in br:
        log(f"    {b['what']}: {b['counts'][0]} -> {b['counts'][1]} between mu = {b['between_mu'][0]} and {b['between_mu'][1]}")
    digest_obj = [{k: v for k, v in t.items()} for t in table]
    gd = C.sha256_obj(json.loads(json.dumps(digest_obj, default=str)))
    save("sweep_summary.json", {"version": VERSION, "status_lists": summ, "table": table, "Y3_findings": y3,
                                "Y4_findings": y4, "brackets": br, "grid_digest": gd})
    log(f"GRID DIGEST sha256 = {gd}  (37 couplings; timings excluded)")
    log("SWEEP DONE")


def main():
    global OUT, LOGF
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out")
    ap.add_argument("--stage", default="all", choices=["calib", "y2", "grid", "all"])
    ap.add_argument("--mode", default="crossing", choices=["crossing"])
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    ap.add_argument("--job", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--jobdir", help=argparse.SUPPRESS)
    ap.add_argument("--w", help=argparse.SUPPRESS)
    ap.add_argument("--mu", help=argparse.SUPPRESS)
    ap.add_argument("--key", help=argparse.SUPPRESS)
    ap.add_argument("--seed", type=int, help=argparse.SUPPRESS)
    ap.add_argument("--y2", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--mutant", help=argparse.SUPPRESS)
    ap.add_argument("--mutant-w", dest="mutant_w", help=argparse.SUPPRESS)
    ap.add_argument("--c", help=argparse.SUPPRESS)          # S3 only (deviation D-S3-3)
    ap.add_argument("--point", help=argparse.SUPPRESS)      # S2 only (deviation log C-5): "b2,m2"
    ap.add_argument("--compute-point", dest="compute_point", help=argparse.SUPPRESS)   # S2 planted bug Q-M3 only
    a = ap.parse_args()
    a.repo = os.path.abspath(a.repo)
    if a.job:
        job_main(a)
        return
    OUT = os.path.abspath(a.out)
    os.makedirs(OUT, exist_ok=True)
    LOGF = open(os.path.join(OUT, "SWEEP_LOG.txt"), "a", encoding="utf-8", newline="\n")
    ch = code_hash()
    log(f"{VERSION}  mode=crossing  stage={a.stage}  start {time.strftime('%Y-%m-%d %H:%M:%S')}  "
        f"python {sys.version.split()[0]}  workers {a.workers}")
    log(f"code hash {ch}")
    C.setup(a.repo)
    log("pinned inputs: OK (B20, B22, four B36 certificates match their SHA-256)")
    jobs = grid()
    log(f"grid: {len(jobs)} couplings (36 rational mu = 0.100 .. 0.170 step 0.002, plus the witness w = 823/47648)")
    stages = ["calib", "y2", "grid"] if a.stage == "all" else [a.stage]
    for st in stages:
        t0 = time.time()
        {"calib": lambda: stage_calib(a, ch, jobs), "y2": lambda: stage_y2(a, ch, jobs),
         "grid": lambda: stage_grid(a, ch, jobs)}[st]()
        log(f"   ({st}: {time.time() - t0:.0f} s)")
    log(f"end {time.strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()

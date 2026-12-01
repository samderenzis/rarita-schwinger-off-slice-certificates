"""GEN43 Paper 3 / C26 runner (Claude-written 2026-12-01) under pre-registration v3
(GEN43_P3_C26_PREREGISTRATION_2026-12-01_0734.md; ChatGPT round-3 GO; owner: "accept v3, build the runner").

Usage:
  python run_c26.py --repo PATH\\TO\\rarita-schwinger-off-slice-certificates --out OUTDIR [--stage STAGE] [--workers N]
Stages (run in this order; each refuses to start unless the previous one PASSED, as pre-registered):
  calib     21 synthetic Jordan tests + planted bugs M1-M13 (hosts: certified anchors / synthetic)
  anchors   witness (B22) + four B36 points: validation, m_Q, E2 (+L3/L3b), E1, E3; X1, X4/X8
  controls  35 negative controls (path N; X2) + rotation controls R1, R2 (X6)
  grid      every real crossing root in the 35 cells (X3 by tier, X4, X5, X8, X9) + mirror points
  l5        the whole crossing curve at the witness coupling (C26-L5): exact elimination with the completeness
            rule, exact classification of every candidate and of every m_Q >= 2 point, plus a NUM cross-check of
            the m_Q >= 2 points through the E1 model (independent code path); since 1.2.0 it also writes the exact
            certificates (l5_evidence.json) and re-verifies them with an independent SymPy-only checker; since
            1.3.0 it also reproduces the candidate generation independently (SymPy, random combinations,
            evaluation/interpolation of the resultants) and checks that every real candidate is settled
  all       calib, anchors, controls, grid, l5
Resumable: per-point results are cached in OUTDIR/cache/. Stop rules: any failed check -> STOP, written to the log.
"""
import argparse
import json
import os
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from c26 import common as C            # noqa: E402

VERSION = "c26-runner 1.3.0 (2026-12-01)"
OUT = None
LOGF = None


def log(msg=""):
    print(msg, flush=True)
    if LOGF:
        LOGF.write(msg + "\n")
        LOGF.flush()


def save(name, obj):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=1, default=str)


def load(name):
    p = os.path.join(OUT, name)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as fh:
            return json.load(fh)
    return None


def stop(msg):
    log(f"STOP: {msg}")
    save("STOP.json", {"stop": msg, "time": time.strftime("%Y-%m-%d %H:%M")})
    sys.exit(2)


# ---------------- anchors ----------------

def anchor_points(ctx):
    from c26 import points as PT
    from c26.points import F
    pts = []
    # witness (B22): eps = 0 -> theta = 0
    c22 = C.load_cert("G5-B22-jordan-slice-crossing.json")
    pt = c22["objects"]["point"]
    w = F(pt["mu2"])
    assert w == C.W_WIT and F(pt["eps"]) == 0
    p = PT.point("CROSSING", "anchor", w, F(pt["tau"]), [F(0), F(1)], [F(0), F(0)], name="witness B22")
    p["certified_ranks"] = json.loads(c22["objects"]["claimed_ranks"]) if isinstance(c22["objects"]["claimed_ranks"], str) else c22["objects"]["claimed_ranks"]
    pts.append(p)
    for name in sorted(n for n in C.PINNED if n.startswith("G5-B36")):
        c = C.load_cert(name)
        o = c["objects"]
        w, tau = F(o["point"]["w"]), F(o["point"]["tau"])
        praw = [F(z) for z in o["theta"]["p"]]
        lo, hi = (F(z) for z in o["theta"]["interval"])
        # the factor of the certificate's p that has the root in the interval (C1 needs irreducible p)
        roots = PT.real_roots_exact(praw)
        cand = [(cf, iv) for cf, iv in roots if lo <= iv[0] and iv[1] <= hi]
        if len(cand) != 1:
            # refine via the certificate's interval: pick the factor with a root in (lo, hi)
            from gen43_trackb.mv import poly as UP
            cand = [(cf, [lo, hi]) for cf, _ in {tuple(cf): (cf, iv) for cf, iv in roots}.values()
                    if UP.count_roots_open(cf, lo, hi) == 1]
        if len(cand) != 1:
            stop(f"anchor {name}: cannot identify the irreducible factor")
        cf, iv = cand[0]
        q = PT.point("CROSSING", "anchor", w, tau, cf, iv, name=name[:-5])
        cr = o["claimed_ranks"]
        q["certified_ranks"] = json.loads(cr) if isinstance(cr, str) else cr
        pts.append(q)
    return pts


def analyse(ctx, pt, e1=False, e3=True, xi=None):
    """Validation, m_Q, E2 (+L3), optionally E1, E3. Returns a result dict (never raises; errors recorded)."""
    from c26 import points as PT, e2 as E2, e3 as E3, e1 as E1
    res = {"point": pt}
    try:
        t0 = time.time()
        ok, lg = PT.validate(ctx, pt)
        res["validation"] = [[k, bool(v)] for k, v in lg]
        res["valid"] = ok
        if not ok:
            return res
        mq = PT.m_Q(ctx, pt)
        res["m_Q"] = mq
        o = E2.run_point(ctx, pt)
        res["E2"] = {k: v for k, v in o.items()}
        res["E2"]["type_plus_r"] = C.type_str(C.type_from_ranks(o["ranks_plus_r"]))
        res["E2"]["alg_mult_plus_r"] = 12 - o["ranks_plus_r"][-1]
        res["L2_ok"] = (12 - o["ranks_plus_r"][-1] == 4 + mq)
        l3 = o["l3"]
        if l3.get("applicable"):
            pred = sorted(l3["pred_type"], reverse=True)
            res["L3_pred_type"] = C.type_str(pred)
            res["L3_consistent"] = (pred == C.type_from_ranks(o["ranks_plus_r"]))
            res["l3_m_mid_equals_m_Q"] = (l3["m_mid"] == mq)
        res["t_E2"] = round(time.time() - t0, 1)
        if e1:
            t1 = time.time()
            r1 = E1.run_point(pt, xi=xi, traces=bool(xi))
            res["E1"] = {"checks": [[k, bool(v)] for k, v in r1["checks"]],
                         "ranks_plus_r": r1.get("ranks_plus_r"), "ranks_minus_r": r1.get("ranks_minus_r")}
            res["E1_agrees_E2"] = (r1.get("ranks_plus_r") == o["ranks_plus_r"]
                                   and r1.get("ranks_minus_r") == o["ranks_minus_r"])
            res["t_E1"] = round(time.time() - t1, 1)
        if e3:
            res["E3"] = E3.run_point(ctx, pt)
    except Exception as ex:                      # recorded, never silently skipped
        res["error"] = f"{type(ex).__name__}: {ex}"
        res["traceback"] = traceback.format_exc()
    return res


# ---------------- stages ----------------

def stage_calib(ctx):
    from c26 import synthetic as SY, mutants as MU, points as PT, e1 as E1, e2 as E2
    log("== CALIB: synthetic Jordan tests (7 cases x 3 draws)")
    sy = SY.run()
    for r in sy:
        log(f"  {r['case']:26s} draw {r['draw']}: want {r['want']:8s} direct {r['direct']:8s} L3 {r['l3']:8s} "
            f"{'PASS' if r['pass'] else 'FAIL'}")
    n_ok = sum(r["pass"] for r in sy)
    log(f"  synthetic: {n_ok}/{len(sy)}")
    log("== CALIB: planted bugs M1-M13 (host: certified anchor B36 tau = 1/20)")
    anchors = anchor_points(ctx)
    host = [a for a in anchors if a["tau"] == "1/20"][0]
    mq = PT.m_Q(ctx, host)
    he2 = E2.run_point(ctx, host)
    he1 = E1.run_point(host)
    log(f"  host m_Q = {mq}; host ranks E2 {he2['ranks_plus_r']}, E1 {he1.get('ranks_plus_r')} "
        f"(certified {host['certified_ranks']})")
    mu = MU.run(ctx, host, mq, he2, he1, log=log)
    by_id = {}
    for m in mu:
        by_id.setdefault(m["mutant"], []).append(m["caught"])
    caught = sum(1 for k, v in by_id.items() if all(x is True for x in v))
    equiv = [k for k, v in by_id.items() if any(x == "EQUIVALENT" for x in v)]
    na = [k for k, v in by_id.items() if any(x == "NOT APPLICABLE" for x in v)]
    missed = [k for k, v in by_id.items() if any(x is False for x in v)]
    log(f"  planted bugs: {caught}/14 (M1-M13 + M3b) caught on every applicable engine; equivalent: {equiv}; "
        f"not applicable: {na}; MISSED: {missed}")
    out = {"synthetic": sy, "synthetic_pass": n_ok, "mutants": mu, "mutants_caught": caught,
           "mutants_equivalent": equiv, "mutants_not_applicable": na, "mutants_missed": missed,
           "PASS": (n_ok == 21 and not missed and not na and equiv in ([], ["M3"])
                    and all(x is True for x in by_id.get("M3b", [False]))
                    and caught == 14 - len(equiv)),
           "deviation": "D1 (see DEVIATIONS.md): M3 equivalent at the host; M3b added and must be caught"}
    save("calib.json", out)
    if not out["PASS"]:
        stop("calibration failed (synthetic or planted bugs)")
    log("CALIB PASS" + (f" (equivalent mutants reported: {equiv})" if equiv else ""))


def stage_anchors(ctx):
    if not (load("calib.json") or {}).get("PASS"):
        stop("anchors refused: calib has not passed")
    log("== ANCHORS (X1): witness B22 + four B36 points; E2 + L3, E1, E3")
    out = []
    for a in anchor_points(ctx):
        r = analyse(ctx, a, e1=True, e3=True)
        e2r = r.get("E2", {}).get("ranks_plus_r")
        r["X1_ok"] = (e2r == a["certified_ranks"] and r.get("E1", {}).get("ranks_plus_r") == a["certified_ranks"])
        out.append(r)
        log(f"  {a.get('name', '')[:44]:44s} valid {r.get('valid')} m_Q {r.get('m_Q')} E2 {e2r} "
            f"E1 {r.get('E1', {}).get('ranks_plus_r')} cert {a['certified_ranks']} L3 {r.get('L3_pred_type')} "
            f"E3 {r.get('E3', {}).get('blocks_read')} {'OK' if r['X1_ok'] else 'FAIL'} {r.get('error', '')}")
    ok = all(r["X1_ok"] and r.get("L3_consistent") and r.get("L2_ok") and r.get("E1_agrees_E2") for r in out)
    save("anchors.json", {"anchors": out, "PASS": ok})
    if not ok:
        stop("X1 anchors not reproduced (or L2/L3/E1-E2 check failed)")
    log("ANCHORS PASS")


def stage_controls(ctx):
    from c26 import points as PT, e1 as E1, e2 as E2
    if not (load("anchors.json") or {}).get("PASS"):
        stop("controls refused: anchors have not passed")
    log("== CONTROLS: negative controls (path N, X2), one per grid cell")
    neg = []
    for w in C.GRID_W:
        for tau in C.GRID_TAU:
            cr, ex = PT.cell_crossings(ctx, w, tau)
            nc = PT.negative_control(ctx, w, tau, cr or [])
            rec = {"w": C.fs(w), "tau": C.fs(tau), "status": nc["status"]}
            if nc["status"] == "OK":
                r = analyse(ctx, nc["point"], e1=False, e3=False)
                rec.update({"k": nc["k"], "theta": nc["point"]["interval"][0], "valid": r.get("valid"),
                            "m_Q": r.get("m_Q"), "ranks": r.get("E2", {}).get("ranks_plus_r"),
                            "X2_ok": r.get("m_Q") == 0 and r.get("E2", {}).get("ranks_plus_r") == [12, 8, 8],
                            "error": r.get("error")})
            else:
                rec["reason"] = nc.get("reason")
            neg.append(rec)
            log(f"  w {rec['w']:12s} tau {rec['tau']:5s} {rec['status']:12s} theta {rec.get('theta', '-'):>14s} "
                f"m_Q {rec.get('m_Q')} ranks {rec.get('ranks')} {'OK' if rec.get('X2_ok') else rec.get('reason', 'FAIL')}")
    log("== CONTROLS: rotation controls R1, R2 (X6), E1, B36 points tau = 1/20 and 11/100, t = 1/2")
    anchors = {a["tau"]: a for a in anchor_points(ctx)}
    rot = []
    for tag, tau_s, plane in (("R1", "1/20", (0, 1)), ("R2", "11/100", (2, 3))):
        a = anchors[tau_s]
        ident, xr = E1.rotation_identity(a, plane)
        base = E1.run_point(a, traces=True)
        rotd = E1.run_point(a, xi=xr, traces=True)
        Fb = base["_F"]
        tr_ok = all(Fb.iszero(Fb.sub(x, y)) for x, y in zip(base["_traces"], rotd["_traces"]))
        rec = {"tag": tag, "plane": list(plane), "identity": ident,
               "ranks_base": base["ranks_plus_r"], "ranks_rot": rotd["ranks_plus_r"],
               "ranks_equal": base["ranks_plus_r"] == rotd["ranks_plus_r"]
                              and base["ranks_minus_r"] == rotd["ranks_minus_r"],
               "power_traces_equal": tr_ok,
               "checks_rot": [[k, bool(v)] for k, v in rotd["checks"]]}
        rec["X6_ok"] = (list(ident.values())[3] and list(ident.values())[4] and rec["ranks_equal"] and tr_ok
                        and all(v for _, v in rotd["checks"]))
        rot.append(rec)
        log(f"  {tag}: similarity identity {list(ident.values())[3]}, L-relation {list(ident.values())[4]}, "
            f"ranks {rec['ranks_base']} vs {rec['ranks_rot']}, traces equal {tr_ok} -> {'OK' if rec['X6_ok'] else 'FAIL'}")
    ok_neg = all(r.get("X2_ok") for r in neg if r["status"] == "OK") and not any(r["status"] == "INCONCLUSIVE" for r in neg)
    ok = ok_neg and all(r["X6_ok"] for r in rot)
    save("controls.json", {"negative": neg, "rotation": rot, "PASS": ok,
                           "unavailable": [(r["w"], r["tau"]) for r in neg if r["status"] == "UNAVAILABLE"]})
    if not ok:
        stop("controls failed (X2 or X6)")
    log("CONTROLS PASS")


def _grid_job(args):
    repo, pt, e1 = args
    C.setup(repo)
    from c26 import points as PT
    ctx = PT.Ctx()
    return analyse(ctx, pt, e1=e1, e3=True)


def stage_grid(ctx, workers):
    from c26 import points as PT
    if not (load("controls.json") or {}).get("PASS"):
        stop("grid refused: controls have not passed")
    log("== GRID: every real crossing root with d0 != 0 in the 35 cells, plus the mirror points (tau = -1/5)")
    cells, jobs = [], []
    anchors = anchor_points(ctx)
    for w, tau in [(w, t) for w in C.GRID_W for t in C.GRID_TAU] + [C.MIRROR]:
        cr, ex = PT.cell_crossings(ctx, w, tau, set_="grid" if (w, tau) != C.MIRROR else "mirror")
        if cr is None:
            cells.append({"w": C.fs(w), "tau": C.fs(tau), "status": "g identically zero"})
            continue
        cells.append({"w": C.fs(w), "tau": C.fs(tau), "n_roots": len(cr), "excluded_d0": len(ex)})
        for k, pt in enumerate(cr):
            pt["tier"] = tier(pt, anchors, w)
            e1 = (w == C.W_WIT and (k == 0 or (w, tau) == C.MIRROR))   # pre-fixed E1 set
            jobs.append((pt, e1))
    log(f"  cells: {len(cells)}; crossing points: {len(jobs)}; E1 fixed set: {sum(e for _, e in jobs)}")
    cache = os.path.join(OUT, "cache")
    os.makedirs(cache, exist_ok=True)
    todo, results = [], {}
    for pt, e1 in jobs:
        f = os.path.join(cache, pt["id_hash"] + ".json")
        if os.path.exists(f):
            with open(f, encoding="utf-8") as fh:
                results[pt["id_hash"]] = json.load(fh)
        else:
            todo.append((pt, e1))
    log(f"  cached: {len(results)}; to run: {len(todo)}; workers: {workers}")
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for res in ex.map(_grid_job, [(C.REPO, pt, e1) for pt, e1 in todo]):
            h = res["point"]["id_hash"]
            results[h] = res
            with open(os.path.join(cache, h + ".json"), "w", encoding="utf-8") as fh:
                json.dump(res, fh, default=str)
            p = res["point"]
            log(f"  w {p['w']:12s} tau {p['tau']:5s} #{p.get('index')} {p['tier'][:12]:12s} m_Q {res.get('m_Q')} "
                f"E2 {res.get('E2', {}).get('ranks_plus_r')} L3 {res.get('L3_pred_type')} "
                f"cons {res.get('L3_consistent')} E1 {res.get('E1', {}).get('ranks_plus_r', '-')} "
                f"E3 {res.get('E3', {}).get('blocks_read')} {res.get('error', '')}")
    ordered = [results[pt["id_hash"]] for pt, _ in jobs]
    summary = summarise(ordered)
    save("grid.json", {"cells": cells, "points": ordered, "summary": summary})
    log(json.dumps(summary, indent=1))
    digest = [{"id": r["point"]["id_hash"], "tier": r["point"].get("tier"), "m_Q": r.get("m_Q"),
               "E2+": r.get("E2", {}).get("ranks_plus_r"), "E2-": r.get("E2", {}).get("ranks_minus_r"),
               "L3": r.get("L3_pred_type"), "c_zero": r.get("E2", {}).get("l3", {}).get("c_zero"),
               "rank_K": r.get("E2", {}).get("l3", {}).get("rank_K"),
               "E1+": r.get("E1", {}).get("ranks_plus_r"), "E3": r.get("E3", {}).get("blocks_read")}
              for r in sorted(ordered, key=lambda r: r["point"]["id_hash"])]
    save("RESULT_DIGEST.json", digest)
    log(f"RESULT DIGEST sha256 = {C.sha256_obj(digest)}  ({len(digest)} points; timings excluded)")
    if summary["engine_disagreements"] or summary["L3_inconsistent"] or summary["L2_fail"] or summary["errors"]:
        stop("grid: an engine disagreement, an L3/L3b inconsistency, an L2 failure or an error (see grid.json)")
    log("GRID DONE (findings, if any, are in the summary)")


def tier(pt, anchors, w):
    if w != C.W_WIT:
        return "new prediction"
    from c26.points import F
    for a in anchors:
        if a["w"] == pt["w"] and a["tau"] == pt["tau"] and a["p"] == pt["p"]:
            al, ah = F(a["interval"][0]), F(a["interval"][1])
            bl, bh = F(pt["interval"][0]), F(pt["interval"][1])
            if not (ah < bl or bh < al):
                return "reproduction"
    return "exact confirmation of earlier NUM"


def summarise(rs):
    from collections import Counter, defaultdict
    by = defaultdict(Counter)
    s = {"points": len(rs), "errors": [], "engine_disagreements": [], "L3_inconsistent": [], "L2_fail": [],
         "findings_mQ1_semisimple": [], "hyp_a_fail": [], "LambdaV_not_invertible": []}
    for r in rs:
        p = r["point"]
        key = f"{p['w']}|{p['tau']}|{p.get('index')}"
        if r.get("error"):
            s["errors"].append(key)
            continue
        if not r.get("valid"):
            s["errors"].append(key + " (validation)")
            continue
        t = r["E2"]["type_plus_r"]
        by[f"tier={p['tier']}; m_Q={r['m_Q']}"][t] += 1
        if "E1_agrees_E2" in r and not r["E1_agrees_E2"]:
            s["engine_disagreements"].append(key)
        if r.get("L3_consistent") is False:
            s["L3_inconsistent"].append(key)
        if not r.get("L2_ok"):
            s["L2_fail"].append(key)
        if r["m_Q"] == 1 and r["E2"]["l3"].get("c_zero"):
            s["findings_mQ1_semisimple"].append(key)
        if r["E2"]["l3"].get("hyp_a") is False:
            s["hyp_a_fail"].append(key)
        if r["m_Q"] >= 1 and r["E2"]["l3"].get("LambdaV_invertible") is not True:
            s["LambdaV_not_invertible"].append(key)
    s["types_by_tier_and_mQ"] = {k: dict(v) for k, v in by.items()}
    return s


def stage_l5(ctx):
    from c26 import l5 as L5, l5num as L5N
    if not (load("controls.json") or {}).get("PASS") or load("grid.json") is None:
        stop("l5 refused: controls/grid have not completed")
    log("== L5: whole crossing curve at w = 823/47648 (exact elimination; completeness rule of v3)")
    rec = L5.run(ctx, log=log)
    log(f"  L5 exact part: {rec['status']} ({rec['seconds']} s)")
    # NUM cross-check of the m_Q >= 2 points through the E1 model
    import mpmath as mp
    import flint
    S = L5.build(ctx)
    g, r = S["g"], S["r"]
    Fmq = 2 * S["a2"] * r ** 2 + S["a1"]
    num = []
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
            ev = lambda P: (mp.polyval([mp.mpf(int(c.p)) / int(c.q) for c in reversed(P.coeffs())], t)
                            if not P.is_zero() else mp.mpf(0))
            q0, p1 = ev(D[0]), ev(D[1])
            for sgn in (1, -1):
                th = (-p1 + sgn * mp.sqrt(p1 * p1 - 4 * q0)) / 2
                res = L5N.svd_scaling(t, th, C.W_WIT)
                eps = th / mp.sqrt(mp.mpf(823) / 47648)
                item = {"tau": mp.nstr(t, 15), "theta": mp.nstr(th, 15), "eps": mp.nstr(eps, 10), **res}
                num.append(item)
                log(f"  NUM (E1 model): tau* {item['tau']:>18s} eps* {item['eps']:>14s}  slopes {res['slopes'][:5]}  "
                    f"|PB-BT| {res['|P B - B T|']}")
    rec["mQ_ge2_NUM_E1_model"] = num
    save("l5.json", rec)
    dig = {"status": rec["status"], "candidates": [{k: v for k, v in c.items()} for c in rec["candidates"]],
           "rational": rec["rational_candidates"],
           "mq2": [{k: v for k, v in m.items() if k not in ("note",)} for m in rec["mQ_ge2"]],
           "num_slopes": [n["slopes"][:4] for n in num]}
    log(f"L5 DIGEST sha256 = {C.sha256_obj(json.loads(json.dumps(dig, default=str)))}")
    if rec["status"] != "COMPLETE":
        stop("L5 INCONCLUSIVE (see l5.json)")
    log("== L5 certificates (round-2 review item A): exact evidence + independent SymPy checker")
    ev = L5.evidence(ctx, log=log)
    with open(os.path.join(OUT, "l5_evidence.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(ev, fh, sort_keys=True)
    log(f"L5 EVIDENCE sha256 = {C.sha256_file(os.path.join(OUT, 'l5_evidence.json'))}")
    from c26 import l5check as L5C
    ok, chk_log = L5C.main(C.REPO, os.path.join(OUT, "l5_evidence.json"), os.path.join(OUT, "l5.json"))
    for line in chk_log:
        if LOGF:
            LOGF.write(line + "\n")
    if not ok:
        stop("L5 independent check FAILED")
    log("L5 CHECK PASS (independent SymPy checker: every certificate and every root assignment re-verified)")
    log("== L5 candidate generation, reproduced independently (SymPy; optional strengthening of review item A)")
    from c26 import l5gen as L5G
    ok2, gen_log = L5G.run(C.REPO, os.path.join(OUT, "l5_evidence.json"), os.path.join(OUT, "l5.json"), log=log)
    save("l5_generation_check.json", {"pass": ok2, "lines": gen_log, "seed": 20261201})
    if not ok2:
        stop("L5 independent candidate-generation check FAILED")
    log("L5 COMPLETE")


def main():
    global OUT, LOGF
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--stage", default="all", choices=["calib", "anchors", "controls", "grid", "l5", "all"])
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 2))
    a = ap.parse_args()
    OUT = os.path.abspath(a.out)
    os.makedirs(OUT, exist_ok=True)
    LOGF = open(os.path.join(OUT, "RUN_LOG.txt"), "a", encoding="utf-8", newline="\n")
    log(f"{VERSION}  stage={a.stage}  start {time.strftime('%Y-%m-%d %H:%M:%S')}  python {sys.version.split()[0]}")
    C.setup(a.repo)
    log("pinned inputs: OK (B20, B22, four B36 certificates match their SHA-256)")
    from c26.fields import e1_field
    log(f"E1 arithmetic backend: {e1_field([0, 1]).name}")
    from c26 import points as PT
    ctx = PT.Ctx()
    stages = ["calib", "anchors", "controls", "grid", "l5"] if a.stage == "all" else [a.stage]
    for st in stages:
        t0 = time.time()
        {"calib": lambda: stage_calib(ctx), "anchors": lambda: stage_anchors(ctx),
         "controls": lambda: stage_controls(ctx), "grid": lambda: stage_grid(ctx, a.workers),
         "l5": lambda: stage_l5(ctx)}[st]()
        log(f"   ({st}: {time.time() - t0:.0f} s)")
    log(f"end {time.strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()

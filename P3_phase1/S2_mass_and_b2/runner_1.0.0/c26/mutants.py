"""Planted bugs M1-M13 (v3 section 5, item 6 (i)); Claude-written.

Each mutant is run against a HOST whose correct answer is already certified (an anchor) or synthetic, so no new
GEN43 result is read before calibration passes. "Caught" means the named pre-registered check flags it.
An "equivalent mutant" (output identical to the unmutated run) cannot be caught by any correct checker and is
reported as such, never counted as caught.
"""
import random
from fractions import Fraction

from . import common as C
from . import e1 as E1
from . import e2 as E2
from . import l3 as L3
from . import linalg as LA
from . import points as PT
from . import synthetic as SY


def _alg_mult_ok(ranks, mq):
    return 12 - ranks[-1] == 4 + mq


def run(ctx, host, host_mq, host_e2, host_e1, log=print):
    res = []

    def rec(mid, engine, caught, how, detail=""):
        res.append({"mutant": mid, "engine": engine, "caught": caught, "by": how, "detail": detail})
        log(f"  {mid:4s} {engine:3s} {'CAUGHT' if caught is True else caught}  ({how}) {detail}")

    # M1: r -> r + 1/1000 (E2); caught by the L2 multiplicity check
    o = E2.run_point(ctx, host, with_l3=False, mut="M1")
    rec("M1", "E2", not _alg_mult_ok(o["ranks_plus_r"], host_mq), "L2: 12 - stable rank != 4 + m_Q",
        f"ranks {o['ranks_plus_r']}")
    # M1 on E1: shift by r + 1/1000 inside E1
    F = __import__("c26.fields", fromlist=["e1_field"]).e1_field([Fraction(c) for c in host["p"]])
    T, ch, aux = E1.restricted(F, E1.ray_xi(Fraction(host["tau"])), Fraction(host["w"]))
    r = 1 + Fraction(host["tau"]) ** 2
    Bp = LA.sub_scalar_identity(F, T, F.mul(F.make([r + Fraction(1, 1000)]), aux["D0"]))
    rk = E1.rank_seq(F, Bp)
    rec("M1", "E1", not _alg_mult_ok(rk, host_mq), "L2: 12 - stable rank != 4 + m_Q", f"ranks {rk}")

    # M2: a nearby rational in place of theta, labelled CROSSING; caught by path C, check C2
    ae = PT._ae(ctx, [Fraction(c) for c in host["p"]], [Fraction(x) for x in host["interval"]])
    lo = ae.rational if ae.rational is not None else ae.lo
    th = Fraction(round(lo * 1000), 1000)
    bad = PT.point("CROSSING", "mutant", Fraction(host["w"]), Fraction(host["tau"]), [-th, Fraction(1)], [th, th])
    ok, lg = PT.validate(ctx, bad)
    rec("M2", "C", (not ok) and not dict(lg).get("C2 g(w, theta, tau) = 0", True), "path C check C2 (g = 0)")

    # M3: one entry of A10 changed by +1 (E2); caught if E2 disagrees with E1 or with the certified ranks
    o = E2.run_point(ctx, host, with_l3=True, mut="M3")
    differs = (o["ranks_plus_r"] != host_e2["ranks_plus_r"] or o["l3"].get("rank_K") != host_e2["l3"].get("rank_K"))
    if not differs:
        rec("M3", "E2", "EQUIVALENT", "output identical to the unmutated run (ranks and rank K)",
            f"ranks {o['ranks_plus_r']}")
    else:
        rec("M3", "E2", o["ranks_plus_r"] != host_e1["ranks_plus_r"] or o["ranks_plus_r"] != host.get("certified_ranks"),
            "E1/E2 disagreement or certified-anchor mismatch (X1)")

    # M3b (deviation D1, specified in DEVIATIONS.md before it was run): resonant coupling set exactly to zero
    o = E2.run_point(ctx, host, with_l3=True, mut="M3b")
    caught = (o["ranks_plus_r"] != host_e1["ranks_plus_r"] and o["ranks_plus_r"] != host.get("certified_ranks"))
    rec("M3b", "E2", caught, "E1/E2 disagreement AND certified-anchor mismatch (X1)",
        f"mutated ranks {o['ranks_plus_r']}, L3 c_zero {o['l3'].get('c_zero')}")

    # M4-M8 on E1: caught by the exact checks of E1 step 1-3
    for mid, want in (("M4", "P B = B T exactly (16x12)"), ("M5", "B is 16x12"), ("M6", None),
                      ("M7", "rank B = 12"), ("M8", "P B = B T exactly (16x12)")):
        o = E1.run_point(host, mut=mid)
        if mid == "M6":
            # slice model at an off-slice point: caught by L2 multiplicity or by E1/E2 disagreement
            if o.get("aborted"):
                rec(mid, "E1", True, "an E1 exact check failed", str([k for k, v in o["checks"] if not v]))
            else:
                c1 = not _alg_mult_ok(o["ranks_plus_r"], host_mq)
                c2 = o["ranks_plus_r"] != host_e2["ranks_plus_r"]
                rec(mid, "E1", c1 or c2, "L2 multiplicity / E1-E2 disagreement", f"ranks {o['ranks_plus_r']}")
            continue
        failed = [k for k, v in o["checks"] if not v]
        rec(mid, "E1", want in failed, f"E1 check '{want}'", f"failed checks: {failed}")

    # M9: conjugate transpose for the left null vectors (L3 code); caught by the explicit l B11 = 0 verification
    rng = random.Random(7)
    Fq, A, rr, _ = SY.build(SY.CASES[1], rng)
    Bm = LA.sub_scalar_identity(Fq, A, Fq.make(rr))
    cl = L3.classify(Fq, Bm, conj_mut=True)
    rec("M9", "L3", cl.get("verify_left_null") is False, "explicit verification l (A11 - r) = 0")

    # M10: matrices evaluated at a different real root of the same polynomial than the validated one
    roots = PT.real_roots_exact([Fraction(c) for c in host["p"]])
    other = [iv for c, iv in roots if not (iv[1] < Fraction(host["interval"][0]) or Fraction(host["interval"][1]) < iv[0])]
    alt = [iv for c, iv in roots if iv not in other]
    if alt:
        swapped = dict(host)
        swapped["interval"] = [C.fs(alt[0][0]), C.fs(alt[0][1])]        # id_hash NOT recomputed (the bug)
        ok, lg = PT.validate(ctx, swapped)
        rec("M10", "C", not dict(lg)["C4/N4 identity hash"], "C4 identity hash")
    else:
        rec("M10", "C", "NOT APPLICABLE", "host polynomial has a single real root")

    # M11: float zero test for c (|c| < 1e-12) at a synthetic point where c is exactly ~1e-30
    Fq = SY.QQI()
    Fq2, A, rr, want = SY.build(SY.CASES[1], random.Random(11), tiny=(Fraction(1, 10 ** 30), Fraction(0)))
    Bm = LA.sub_scalar_identity(Fq2, A, Fq2.make(rr))
    exact = L3.classify(Fq2, Bm)
    rho = [12]
    Pw = Bm
    for _ in range(13):
        rho.append(LA.rank(Fq2, Pw))
        if rho[-1] == rho[-2]:
            break
        Pw = LA.matmul(Fq2, Pw, Bm)

    class FloatZero(SY.QQI):
        def iszero(self, a):
            return abs(float(a[0])) < 1e-12 and abs(float(a[1])) < 1e-12
    fl = L3.classify(FloatZero(), Bm)
    exact_ok = sorted(exact["pred_type"], reverse=True) == C.type_from_ranks(rho)
    float_ok = sorted(fl.get("pred_type", []), reverse=True) == C.type_from_ranks(rho)
    rec("M11", "L3", exact_ok and not float_ok, "X4: float classification disagrees with exact ranks",
        f"exact {C.type_str(sorted(exact['pred_type'], reverse=True))}, float "
        f"{C.type_str(sorted(fl.get('pred_type', []), reverse=True))}, ranks {rho}")

    # M12: +r used where -r is intended (E2, X9); caught by the sign/root validation
    o = E2.run_point(ctx, host, with_l3=False, mut="M12")
    rec("M12", "E2", o["sign_check"] is False, "sign/root validation (shift used for X9 must be -r)")

    # M13: kind swapped: a crossing point through path N, a control through path C
    sw = dict(host)
    sw["kind"] = "CONTROL"
    ok, lg = PT.validate(ctx, sw)
    rec("M13", "N", not ok, "path N (N1 / N2) or C4 hash", str([k for k, v in lg if not v]))
    nc = PT.negative_control(ctx, Fraction(host["w"]), Fraction(host["tau"]), [host])["point"]
    nc2 = dict(nc)
    nc2["kind"] = "CROSSING"
    ok, lg = PT.validate(ctx, nc2)
    rec("M13", "C", not ok, "path C (C2) or C4 hash", str([k for k, v in lg if not v]))
    return res

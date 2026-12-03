"""Independent reproduction of the L5 candidate generation (optional strengthening of results-review item A).
Claude-written. SymPy + Python Fractions only (no python-flint, no code from l5.py); the conditions F_{j,k} are rebuilt by
l5check.conditions (SymPy).

Method (different from the FLINT engine's "gcd of all 48 resultants"):
  For each row j, fix two random integer combinations Phi_1 = sum lambda_k F_{j,k} and Phi_2 = sum mu_k F_{j,k}
  (seeded, so reproducible). Every point where all F_{j,k} vanish makes Phi_1 and Phi_2 vanish too, so every candidate
  tau* is a root of H_j = gcd(Res_theta(g, Phi_1), Res_theta(g, Phi_2)).
  Res_theta(g, Phi_i)(tau) is computed EXACTLY by evaluation at rational tau0 (where the theta-degrees do not drop),
  a univariate resultant over Q (after reducing Phi mod g), and Newton interpolation through deg+1 points, with one
  extra point as a consistency check.
  Then every real root of H_j in (-1, 1) must be a root of a candidate factor the L5 engine listed and settled
  (from l5_evidence.json and l5.json): after dividing those factors out of H_j as often as possible, no real root
  may remain in (-1, 1).
"""
import random
from fractions import Fraction

import sympy as sp

from . import l5check as K

TH, TA = K.TH, K.TA


def _q(x):
    return Fraction(int(x.p), int(x.q))


def univ_res(g0, phi0):
    """Res_theta(g0, phi0) over Q for univariate polys (Poly in theta), deg g0 = 4 exactly.
    Uses Res(g, phi) = lc(g)^(deg phi - deg h) * Res(g, h) with h = phi mod g (h != 0), Res(g,0) = 0."""
    h = phi0.rem(g0)
    if h.is_zero:
        return Fraction(0)
    dphi, dh = phi0.degree(), h.degree()
    lc = g0.LC()
    val = sp.resultant(g0.as_expr(), h.as_expr(), TH)
    return _q(sp.Rational(lc) ** (dphi - dh) * sp.Rational(val))


def newton_interp(xs, ys):
    n = len(xs)
    coef = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (xs[i] - xs[i - j])
    # expand to monomial basis
    poly = [Fraction(0)] * n
    for i in range(n - 1, -1, -1):
        # poly = poly * (x - xs[i]) + coef[i]
        new = [Fraction(0)] * n
        for k in range(n - 1):
            new[k + 1] += poly[k]
            new[k] -= poly[k] * xs[i]
        new[0] += coef[i]
        poly = new
    return poly


def resultant_poly(g, Phi):
    """Exact Res_theta(g, Phi)(tau) by evaluation/interpolation. Returns (sympy Poly in tau, ok, bound, audit).
    Sweep D-S2 (pre-registration v3 section 3.4, G1-G3): the audit record keeps the degrees a, b, c, e, the
    Sylvester bound c*b + a*e, every sample point used and every point skipped (leading coefficient zero)."""
    a, b = sp.Poly(g.as_expr(), TH).degree(), sp.Poly(g.as_expr(), TA).degree()
    c, e = sp.Poly(Phi.as_expr(), TH).degree(), sp.Poly(Phi.as_expr(), TA).degree()
    audit = {"a_deg_theta_g": a, "b_deg_tau_g": b, "c_deg_theta_Phi": c, "e_deg_tau_Phi": e,
             "G1_Phi_nonzero": not Phi.is_zero, "G1_deg_theta_Phi_ge_1": c >= 1}
    if Phi.is_zero or c < 1:
        audit["G1"] = False
        return sp.Poly(0, TA, domain="QQ"), False, None, audit
    audit["G1"] = True
    bound = c * b + a * e
    audit["G2_sylvester_bound"] = bound
    lcg = sp.Poly(sp.Poly(g.as_expr(), TH).LC(), TA, domain="QQ")
    lcp = sp.Poly(sp.Poly(Phi.as_expr(), TH).LC(), TA, domain="QQ")
    xs, ys, skipped = [], [], []
    k = 0
    while len(xs) < bound + 2:
        k += 1
        t0 = Fraction(k, 7) * (1 if k % 2 else -1)
        tr = sp.Rational(t0.numerator, t0.denominator)
        if lcg.eval(tr) == 0 or lcp.eval(tr) == 0:
            skipped.append(str(t0))      # G3: a leading theta-coefficient vanishes here: not used
            continue
        g0 = sp.Poly(g.as_expr().subs(TA, tr), TH, domain="QQ")
        p0 = sp.Poly(Phi.as_expr().subs(TA, tr), TH, domain="QQ")
        assert g0.degree() == a and p0.degree() == c
        xs.append(t0)
        ys.append(univ_res(g0, p0))
    audit["G3_points_used"] = [str(x) for x in xs[:-1]]
    audit["G3_extra_point"] = str(xs[-1])
    audit["G3_points_skipped"] = skipped
    audit["G3_rule"] = "rational, distinct; neither leading theta-coefficient vanishes (checked exactly)"
    cf = newton_interp(xs[:-1], ys[:-1])
    x, y = xs[-1], ys[-1]
    v = Fraction(0)
    for co in reversed(cf):
        v = v * x + co
    ok = (v == y)
    audit["extra_point_check"] = ok
    P = sp.Poly([sp.Rational(co.numerator, co.denominator) for co in reversed(cf)], TA, domain="QQ")
    audit["G4_resultant_nonzero"] = not P.is_zero
    audit["resultant_degree"] = P.degree() if not P.is_zero else None
    return P, ok, bound, audit


def run(repo, evidence_path, l5json_path, seed=20261201, log=print, w=None, audit_out=None, point=None):
    import json
    import sys
    if repo not in sys.path:
        sys.path.insert(0, repo)
    from fractions import Fraction as Fr
    from gen43_trackb.mv.g5_claims import _model, _restricted
    from gen43_trackb.mv.mpoly import MPoly
    import glob
    import os
    certdir = os.path.join(repo, "gen43_trackb", "stageb", "certificates")
    w = Fr(823, 47648) if w is None else Fr(w)       # sweep D-S2: expected w (default: witness)
    if point is not None:            # S2 (deviation log C-4): rebuild from the EXPECTED (b2, m2) through ctx_free
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        from c26 import ctx_free as CF
        o = CF.compute(*point)
        M = o["M"]
        g_mp = o["g"]
    else:
        c36 = json.load(open(glob.glob(os.path.join(certdir, "G5-B36-offslice-crossing-tau=1_20-*.json"))[0]))
        c20 = json.load(open(os.path.join(certdir, "G5-B20-crossing-poly-and-disc.json")))
        M, _ = _model(c36)
        g_mp = MPoly.from_json(c20["objects"]["claimed_g"])
    Rr = _restricted(M)
    K.Z = sp.Poly(0, TH, TA, domain="QQ")
    g = K.mp_to_poly(g_mp, w)
    d0 = K.gp_to_pair(Rr["d0"], w)[0]
    rP = sp.Poly(1 + TA ** 2, TH, TA, domain="QQ")
    At = [[K.gp_to_pair(e, w) for e in row] for row in Rr["At"]]
    Bm = [[(K.cs(At[i][j], (rP * d0, K.Z)) if i == j else At[i][j]) for j in range(12)] for i in range(12)]
    ev = json.load(open(evidence_path))
    l5 = json.load(open(l5json_path))
    # settled candidate factors (non-linear: from the evidence settlements; linear: rational taus classified)
    settled = [sp.Poly([K.R(c) for c in reversed(s["factor"])], TA, domain="QQ") for s in ev["settlements"]
               if s["settled"] in ("eliminated", "excluded_d0", "excluded_E1")]
    rational = sorted({c["tau"] for c in l5["rational_candidates"]} | set(l5.get("rational_candidates_without_points", [])))
    settled += [sp.Poly(TA - K.R(t), TA, domain="QQ") for t in rational]
    rng = random.Random(seed)
    ok_all = True
    lines = []
    G_audit, gfail = [], []
    for j in range(4):
        conds = K.conditions(Bm, j)
        Rs = []
        for comb in range(2):
            lam = [rng.randint(-9, 9) or 1 for _ in conds]
            Phi = K.Z
            for l_, F in zip(lam, conds):
                Phi = Phi + F * l_
            P, ok, bound, aud = resultant_poly(g, Phi)
            aud.update({"row": j, "combination": comb + 1, "lambda": lam})
            G_audit.append(aud)
            Rs.append(P)
            if not aud["G1"]:
                gfail.append(f"G1 row {j} comb {comb + 1}")
            elif P.is_zero:
                gfail.append(f"G4 row {j} comb {comb + 1}: resultant identically zero")
            lines.append(f"  row {j} combination {comb + 1}: Res degree {P.degree() if not P.is_zero else '-'} "
                         f"(bound {bound}), extra-point check {'OK' if ok else 'FAIL'}")
            log(lines[-1])
            ok_all &= ok and not P.is_zero
        if any(R_.is_zero for R_ in Rs):
            continue
        H = sp.gcd(Rs[0], Rs[1])
        G_audit.append({"row": j, "G4_gcd_nonzero": not H.is_zero, "gcd_degree": H.degree()})
        if H.is_zero:
            gfail.append(f"G4 row {j}: gcd identically zero")
            ok_all = False
            continue
        # divide out every settled factor as often as possible
        Hr = H
        for f in settled:
            while True:
                q, r = sp.div(Hr, f)
                if r.is_zero and Hr.degree() > 0:
                    Hr = q
                else:
                    break
        n_left = K.count_open(Hr.as_expr() if Hr.degree() > 0 else sp.Integer(1)) if Hr.degree() > 0 else 0
        good = (n_left == 0)
        ok_all &= good
        lines.append(f"  row {j}: H_j = gcd of the two resultants has degree {H.degree()}; after removing the settled "
                     f"candidate factors, real roots left in (-1,1): {n_left} -> {'OK' if good else 'FAIL'}")
        log(lines[-1])
    log("L5 GENERATION CHECK " + ("PASS" if ok_all else "FAIL"))
    if audit_out is not None:
        audit_out.update({"seed": seed, "w": str(w), "G_audit": G_audit, "G_failures": gfail,
                          "leftover_ok": all("-> OK" in x for x in lines if "real roots left" in x)})
    return ok_all, lines

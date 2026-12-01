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
    """Exact Res_theta(g, Phi)(tau) by evaluation/interpolation. Returns sympy Poly in tau."""
    dgt, dgx = sp.Poly(g.as_expr(), TA).degree(), sp.Poly(g.as_expr(), TH).degree()
    dpt, dpx = sp.Poly(Phi.as_expr(), TA).degree(), sp.Poly(Phi.as_expr(), TH).degree()
    bound = dgx * dpt + dpx * dgt
    xs, ys = [], []
    k = 0
    while len(xs) < bound + 2:
        k += 1
        t0 = Fraction(k, 7) * (1 if k % 2 else -1)
        g0 = sp.Poly(g.as_expr().subs(TA, sp.Rational(t0.numerator, t0.denominator)), TH, domain="QQ")
        p0 = sp.Poly(Phi.as_expr().subs(TA, sp.Rational(t0.numerator, t0.denominator)), TH, domain="QQ")
        if g0.degree() != dgx or p0.degree() != dpx:
            continue                       # degree drop: skip (keeps the specialisation property exact)
        xs.append(t0)
        ys.append(univ_res(g0, p0))
    c = newton_interp(xs[:-1], ys[:-1])
    # consistency check at the extra point
    x, y = xs[-1], ys[-1]
    v = Fraction(0)
    for a in reversed(c):
        v = v * x + a
    ok = (v == y)
    P = sp.Poly([sp.Rational(a.numerator, a.denominator) for a in reversed(c)], TA, domain="QQ")
    return P, ok, bound


def run(repo, evidence_path, l5json_path, seed=20261201, log=print):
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
    c36 = json.load(open(glob.glob(os.path.join(certdir, "G5-B36-offslice-crossing-tau=1_20-*.json"))[0]))
    c20 = json.load(open(os.path.join(certdir, "G5-B20-crossing-poly-and-disc.json")))
    w = Fr(823, 47648)
    M, _ = _model(c36)
    Rr = _restricted(M)
    K.Z = sp.Poly(0, TH, TA, domain="QQ")
    g = K.mp_to_poly(MPoly.from_json(c20["objects"]["claimed_g"]), w)
    d0 = K.gp_to_pair(Rr["d0"], w)[0]
    rP = sp.Poly(1 + TA ** 2, TH, TA, domain="QQ")
    At = [[K.gp_to_pair(e, w) for e in row] for row in Rr["At"]]
    Bm = [[(K.cs(At[i][j], (rP * d0, K.Z)) if i == j else At[i][j]) for j in range(12)] for i in range(12)]
    ev = json.load(open(evidence_path))
    l5 = json.load(open(l5json_path))
    # settled candidate factors (non-linear: from the evidence settlements; linear: rational taus classified)
    settled = [sp.Poly([K.R(c) for c in reversed(s["factor"])], TA, domain="QQ") for s in ev["settlements"]
               if s["settled"] in ("eliminated", "excluded_d0")]
    rational = sorted({c["tau"] for c in l5["rational_candidates"]})
    settled += [sp.Poly(TA - K.R(t), TA, domain="QQ") for t in rational]
    rng = random.Random(seed)
    ok_all = True
    lines = []
    for j in range(4):
        conds = K.conditions(Bm, j)
        Rs = []
        for comb in range(2):
            lam = [rng.randint(-9, 9) or 1 for _ in conds]
            Phi = K.Z
            for l_, F in zip(lam, conds):
                Phi = Phi + F * l_
            P, ok, bound = resultant_poly(g, Phi)
            Rs.append(P)
            lines.append(f"  row {j} combination {comb + 1}: Res degree {P.degree()} (bound {bound}), "
                         f"extra-point check {'OK' if ok else 'FAIL'}")
            log(lines[-1])
            ok_all &= ok and not P.is_zero
        H = sp.gcd(Rs[0], Rs[1])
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
    return ok_all, lines

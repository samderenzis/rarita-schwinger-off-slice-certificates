#!/usr/bin/env python3
"""GEN43 Paper 3, S2 post-run diagnostic at b2 = 1 (not a registered computation). Claude-written 2026-12-02.
Recomputes, from the S2 runner (gen43-s2 1.0.0) and the read-only certificates repository:
  g at (b2, m2, w) = (1, 823/142944, 823/47648) and its factorisation over Q; d0(theta); the exact gcds in Q[theta];
  the L5 row-0 conditions (c26/l5.py _row_minors), the first one whose resultant with g vanishes identically, and its
  gcd with g in Q[theta, tau]. Writes a JSON file with every polynomial in full.
Usage: python diag_b2eq1.py --repo <certificates repo> --runner <gen43_s2 folder> --out <json>
"""
import argparse, json, sys
from fractions import Fraction

ap = argparse.ArgumentParser()
ap.add_argument("--repo", required=True); ap.add_argument("--runner", required=True); ap.add_argument("--out", required=True)
a = ap.parse_args()
sys.path[:0] = [a.repo, a.repo + "/B6_audit_q_free", a.runner]
from c26 import common as C
C.setup(a.repo)
C.S2_POINT = (Fraction(1), Fraction(823, 142944))
C.W_WIT = 3 * Fraction(823, 142944)
import flint
import sympy as sp
from c26 import points as PT, l5 as L5
ctx = PT.Ctx()
S = L5.build(ctx)
g = S["g"]
fac = g.factor()
d0 = ctx.d0_theta(C.W_WIT)
th = sp.Symbol("theta")
d0s = sum(sp.Rational(c.numerator, c.denominator) * th ** k for k, c in enumerate(d0))
q1, q2 = 2978 * th ** 2 - 4467 * th - 1778, 2978 * th ** 2 + 4467 * th - 1778
lj, F = L5._row_minors(S["Bm"], 0)
first = None
for k, p in enumerate(F):
    if L5.res_tau(g, p).is_zero():
        first = (k, p)
        break
k, p = first
gg = g.gcd(p)
out = {
    "point": {"b1": "1", "b2": "1", "m2": "823/142944", "w": "823/47648"},
    "g": str(g), "g_factorisation": {"content": str(fac[0]), "factors": [[str(f), int(m)] for f, m in fac[1]]},
    "d0_theta": str(d0s),
    "gcd_Q[theta](d0, q1)": str(sp.gcd(sp.Poly(d0s, th), sp.Poly(q1, th)).as_expr()),
    "gcd_Q[theta](d0, q2)": str(sp.gcd(sp.Poly(d0s, th), sp.Poly(q2, th)).as_expr()),
    "q1_q2_irreducible_over_Q": [len(sp.factor_list(q1)[1]) == 1, len(sp.factor_list(q2)[1]) == 1],
    "q1_q2_discriminant": int(4467 ** 2 + 4 * 2978 * 1778),
    "L5_row0_conditions": len(F),
    "first_condition_with_identically_zero_resultant": {
        "index_in_row0": k, "bidegree_theta_tau": [int(x) for x in p.degrees()], "p": str(p),
        "gcd_Q[theta,tau](g, p)_monic": str(gg),
        "resultant_theta(g, p)_is_identically_zero": True},
    "code": "c26/l5.py: build(), _row_minors(Bm, 0), res_tau(); flint fmpq_mpoly gcd and factor",
}
with open(a.out, "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=1)
print("written", a.out, "condition", k, "bidegree", p.degrees(), "gcd", gg)

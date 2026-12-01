# GEN43 H11 certificate, part (ii) "same objects" (exploratory draft; Claude-written 2026-11-29).
"""Exact cross-engine identity between the two codes that carry H11 and H12:
  * the paper's CHECK 5 code (B6_audit_q_free/bhmap_defs.py, SymPy), where C4-all proves that Psym(xi) is the
    principal symbol of the reduced operator K' derived from the field equations, for all parameters;
  * the project's verifier (gen43_trackb/mv/g5.py, Fraction arithmetic), whose objects carry the certified B0 Jordan
    chains (B36/B42) at the four off-slice points.
Claim checked here, as polynomial identities in (m, lt, eps, pip, xi1..xi4) with lt = sqrt(6)*lam,
q = (1 + eps) lt m / 3, b1 = 1, b2 = 1/3:
  (a) det S^0 (SymPy)              == d0 (verifier)
  (b) d0 * M * Psym(xi) (SymPy)    == Bnum(xi) (verifier),   M = Gamma^{0ak}
  (c) Lsym(xi) (SymPy)             == L(xi) (verifier)
Together with C4-all and the certified B0 chains this links "P is the principal symbol of K'" (H11) to the
very matrices in which the Jordan chains are certified."""
import os, sys, time
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
from bhmap_defs import Model as SModel
from gen43_trackb.mv.g5 import model as vmodel, MM_const
from gen43_trackb.mv.gpoly import F0

m, lt, eps, pip = sp.symbols('m lt eps pip')
xi = sp.symbols('xi1:5')
SYM = [m, lt, eps, pip] + list(xi)

def to_sp(g):
    return sp.expand(sum((sp.Rational(c[0].numerator, c[0].denominator) + sp.I * sp.Rational(c[1].numerator, c[1].denominator))
                         * sp.Mul(*[s**k for s, k in zip(SYM, e)]) for e, c in g.t.items()))

def main():
    t0 = time.time()
    from fractions import Fraction
    V = vmodel("general", 1, Fraction(1, 3))
    v = V.covector()
    S = SModel(m, lt / sp.sqrt(6), 1, sp.Rational(1, 3), pip, q=(1 + eps) * lt * m / 3)
    d0s = sp.expand(S.S[0].det())
    ok_a = sp.expand(d0s - to_sp(V.d0_base)) == 0
    print("(a) det S0 identical in both engines:", ok_a)
    Mc = sp.Matrix(16, 16, lambda i, j: sp.Rational(MM_const()[i][j][0].numerator, MM_const()[i][j][0].denominator)
                   + sp.I * sp.Rational(MM_const()[i][j][1].numerator, MM_const()[i][j][1].denominator))
    P = S.Psym(list(xi))
    lhs = (d0s * Mc * P).applyfunc(lambda z: sp.expand(sp.cancel(z)))
    B = V.Bnum(v)
    bad = [(i, j) for i in range(16) for j in range(16) if sp.expand(lhs[i, j] - to_sp(B[i][j])) != 0]
    print("(b) d0 * M * Psym == Bnum, all 256 entries:", not bad, "" if not bad else f"(first mismatches {bad[:4]})")
    Ls = S.Lsym(list(xi)); Lv = V.L(v)
    badL = [(i, j) for i in range(4) for j in range(16) if sp.expand(Ls[i, j] - to_sp(Lv[i][j])) != 0]
    print("(c) Lsym == L, all 64 entries:", not badL)
    # control: a deliberately wrong charge in the SymPy model must break (b)
    S2 = SModel(m, lt / sp.sqrt(6), 1, sp.Rational(1, 3), pip, q=(1 + eps) * lt * m / 3 + 1)
    P2 = S2.Psym(list(xi)); d2 = sp.expand(S2.S[0].det())
    i, j = 0, 4
    ctrl = sp.expand(sp.cancel(d2 * (Mc * P2)[i, j]) - to_sp(B[i][j])) != 0 or sp.expand(d2 - to_sp(V.d0_base)) != 0
    print("control (charge q+1 in the SymPy model must NOT match):", ctrl)
    ok = ok_a and not bad and not badL and ctrl
    print(f"H11-LINK {'PASS' if ok else 'FAIL'}  ({time.time() - t0:.0f} s)")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())

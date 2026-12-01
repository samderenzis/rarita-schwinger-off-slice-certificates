# GEN43 check C9 (NUMERICAL; Claude-written 2026-11-29). SymPy + mpmath.
"""C9: is the Jordan block independent of the reduction? Abalos's singular-value test on the FULL constrained symbol.

The first-order system for Phi (16 unknowns, after the algebraic elimination psi_0 = W Phi) has 20 equations: the 16
evolution equations R^i and the 4 constraint equations R^0.  Its principal symbol at (z, xi) is the 20 x 16 pencil
    N(z) = [ E(xi) - z M ;  L(xi) ],   E(xi) = sum_j xi_j [Gamma^{ijk} - Gamma^{0ij} (S^0)^{-1} S^k],  M = Gamma^{0ak},
so that the paper's reduced symbol is P = M^{-1}(E + pi' C L) for the hyperbolizer family indexed by pi'.
Abalos (arXiv:1707.05011, abstract): if, at a real characteristic z = lambda, the singular values of the pencil perturbed
along the time direction "behave as O(eps^l), with l >= 2, then there does not exist any hyperbolizer" -- i.e. NO
reduction (choice of how to combine evolution and constraint equations) is strongly hyperbolic there.
This script computes the singular values of N(r + delta) at the four B36/B0 points for delta = 1e-4, 1e-6, 1e-8 and
reports their scaling exponents; a control moves eps off the crossing.  NUMERICAL evidence (60 digits), not a proof;
Abalos's Theorem 7 (exact hypotheses for the rectangular case) has not been read in full.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free")); sys.path.insert(0, os.path.join(ROOT, "B1_persistence_checks"))
import mpmath as mp
import sympy as sp
from bhmap_defs import Model as SModel, g3, G, SP
import persist_common as pc
mp.mp.dps = 60
CONTROL = "--control" in sys.argv

def blk16(fn):
    Mx = sp.zeros(16, 16)
    for i in SP:
        for k in SP:
            Mx[4 * (i - 1):4 * i, 4 * (k - 1):4 * k] = fn(i, k)
    return Mx

def main():
    m, lam, q = sp.symbols('m lam q', positive=True)
    xi = sp.symbols('x1:5')
    S = SModel(m, lam, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=q)
    S0i = S.S[0].inv()
    E = blk16(lambda i, k: sum((xi[j - 1] * (g3(i, j, k) - g3(0, i, j) * S0i * S.S[k]) for j in SP), sp.zeros(4, 4)))
    Mm = S.MMmat
    L = S.Lsym(list(xi))
    f = sp.lambdify([m, lam, q] + list(xi), [E, Mm, L], modules="mpmath")
    out = []
    for fpath in pc.b36_files():
        P = pc.load_point(fpath)
        P["ae"].refine(pc.Fraction(1, 10 ** 55)); iv = P["ae"].interval()
        th = (mp.mpf(iv.lo.numerator) / iv.lo.denominator + mp.mpf(iv.hi.numerator) / iv.hi.denominator) / 2
        mu = mp.sqrt(mp.mpf(823) / 47648); eps = th / mu + (mp.mpf("0.001") if CONTROL else 0)
        mm = mp.sqrt(mp.mpf(823) / 142944); ll = 1 / mp.sqrt(2); qq = (1 + eps) * ll * mp.sqrt(mp.mpf(2) / 3) * mm
        t = mp.mpf(P["tau"].numerator) / P["tau"].denominator; r = 1 + t * t
        Ev, Mv, Lv = [mp.matrix(x.tolist()) for x in f(mm, ll, qq, 2 * t, 0, 1 - t * t, 0)]
        rows = []
        for d in (mp.mpf(10) ** -4, mp.mpf(10) ** -6, mp.mpf(10) ** -8):
            Nm = mp.matrix(20, 16)
            for a in range(16):
                for b in range(16):
                    Nm[a, b] = Ev[a, b] - (r + d) * Mv[a, b]
            for a in range(4):
                for b in range(16):
                    Nm[16 + a, b] = Lv[a, b]
            rows.append(sorted([abs(z) for z in mp.svd_c(Nm, compute_uv=False)]))
        ex = [round(float(mp.log(rows[1][k] / rows[2][k]) / mp.log(100)), 3) for k in range(6)]
        out.append({"point": P["name"], "exponents_6_smallest": ex})
        print(f"{P['name']}: scaling exponents of the 6 smallest singular values of the 20x16 pencil: {ex}")
    want = "control: no exponent 2 expected" if CONTROL else "an exponent 2 means: no hyperbolizer exists (Abalos)"
    print(f"C9 {'CONTROL ' if CONTROL else ''}DONE ({want}; numerical)")
    if not CONTROL:
        json.dump({"check": "C9 Abalos pencil test, 20x16 constrained symbol", "status": "NUMERICAL, Claude-run",
                   "points": out}, open(os.path.join(HERE, "c9_result.json"), "w"), indent=1)

if __name__ == "__main__":
    main()

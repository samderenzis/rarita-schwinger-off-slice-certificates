# GEN43 check C15 (EXACT in Q(i); Claude-written 2026-11-29 19:40 CT). SymPy only; no verifier code.
"""C15: the B07 intertwining identity with P_num and P_red kept apart (round-5 review, F5).

Notation.  P_num(xi) = sum_j xi_j [Gamma^{ijk} - Gamma^{0ij} S0^{-1} S^k + pi' Gamma^0 Gamma^i Gamma^{0jk}]   (16 x 16)
           P_red     = M^{-1} P_num,  M = Gamma^{0ak}  (bhmap_defs.Model.Psym; C4-all: = the paper's P)
           d0 = det S0,  delta = (1 - tau^2)^2,  K = [ -L1 L234 ; delta I_12 ] (16 x 12),  L = [L1 | L234] (4 x 16).
Derivation (all products in this order; dimensions in brackets):
  B07 (verifier) certifies   K [16x12] Ahat [12x12] = delta * N [16x12],   N := M^{-1} Bnum K,  Ahat := rows 4..15 of N.
  H11-LINK (b) certifies     Bnum = d0 * M * P_red          (so the verifier's "d0 P" is d0 * P_num = d0 * M * P_red).
  Hence N = M^{-1} (d0 M P_red) K = d0 P_red K, and K Ahat = delta d0 P_red K, i.e.
        P_red K = K A   with   A := Ahat / (delta d0)   [12 x 12],   exactly, whenever delta, d0 != 0.
  (K is injective because of its delta I_12 block; L K = 0 because L1^2 = delta I_4 (B06), so range K = ker L.)
This script recomputes everything from the SymPy model alone, exactly in Q(i), at two points:
  the paper's witness (eps = 0, tau = 1/10) and a rational off-slice test point (eps = 1/2, tau = 1/3), pi' = 1/2:
  checks L1^2 = delta I, L K = 0, rank K = 12, and P_red K - K (Ahat/(delta d0)) = 0 with Ahat = rows 4..15 of d0 P_red K.
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
import sympy as sp
from bhmap_defs import Model

def ok(flag, text):
    print(("PASS  " if flag else "FAIL  ") + text); return flag

def run(eps, tau):
    m = sp.sqrt(sp.Rational(823, 142944)); lam = 1 / sp.sqrt(2); q = (1 + eps) * lam * sp.sqrt(sp.Rational(2, 3)) * m
    S = Model(m, lam, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=q)
    xi = [2 * tau, 0, 1 - tau ** 2, 0]
    simp = lambda A: A.applyfunc(lambda x: sp.nsimplify(sp.expand(sp.simplify(x))))
    P = simp(sp.Matrix(S.Psym(xi))); L = simp(sp.Matrix(S.Lsym(xi)))
    d0 = sp.nsimplify(sp.simplify(S.S[0].det())); delta = (1 - tau ** 2) ** 2
    L1, L234 = L[:, 0:4], L[:, 4:16]
    K = (-L1 * L234).col_join(delta * sp.eye(12))
    good = True
    good &= ok(simp(L1 * L1) == delta * sp.eye(4), f"eps={eps}, tau={tau}: L1^2 = delta I_4")
    good &= ok(simp(L * K) == sp.zeros(4, 12), "L K = 0 (range K = ker L)")
    good &= ok(K.rank() == 12 and d0 != 0, f"rank K = 12, d0 = {d0} != 0")
    N = simp(d0 * P * K); Ahat = N[4:16, :]
    good &= ok(simp(K * Ahat - delta * N) == sp.zeros(16, 12), "K Ahat = delta * (d0 P_red K)  (the B07 identity, SymPy side)")
    A = simp(Ahat / (delta * d0))
    good &= ok(simp(P * K - K * A) == sp.zeros(16, 12), "P_red K = K A exactly, A = Ahat/(delta d0)")
    return good

if __name__ == "__main__":
    t0 = time.time()
    g = run(sp.Integer(0), sp.Rational(1, 10)) & run(sp.Rational(1, 2), sp.Rational(1, 3))
    print(f"C15 {'PASS' if g else 'FAIL'} ({time.time() - t0:.0f} s)  EXACT in Q(i) at two points; the general identity is B07 + H11-LINK(b)")
    sys.exit(0 if g else 1)

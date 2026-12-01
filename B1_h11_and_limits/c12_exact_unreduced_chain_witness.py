# GEN43 check C12 (EXACT in Q(i); Claude-written 2026-11-29). SymPy only.
"""C12: exact check, at the paper's own witness, of the Jordan chain of the UNREDUCED constrained pencil and of
Abalos's Theorem 7 matrix.  This is the input of the reduction-independence lemma, recomputed from scratch.

Witness: lambda = 1/sqrt(2), m^2 = 823/142944, q = lambda sqrt(2/3) m (eps = 0), xi* = (20/99, 0, 1, 0), r = 101/99.
All entries turn out to lie in Q(i) (checked: no irrational atoms), so every step is exact rational arithmetic.
After the algebraic elimination of psi_0:  T(z) = K - zB,  K = [E ; L] (20 x 16),  B = [M ; 0].
Checks (all exact):
  1. no irrational atoms in E, M, L;  det M != 0;
  2. rank T(r) = 12, so dim ker T(r) = 4 and the left kernel has dimension 8;
  3. Abalos's L7 = U^H B W (U: left kernel, W: right kernel of T(r)) has rank 2, so dim ker L7 = 2 (two Jordan chains);
  4. for each w = W c with c in ker L7, the system T(r) v = B w is solvable exactly (the chain of the unreduced pencil),
     and fails to be solvable for a w in ker T(r) outside W ker L7 (control);
  5. for the paper's reduction (pi' = 0, h = M^{-1}[1, 0]) and for three random rational reductions h (seed 43),
     rank (A_h - r)^j = 12, 10, 10 for j = 1, 2, 3, i.e. dim ker = 4, 6, 6: the paper's Jordan data, reduction by reduction.
EXACT for this one point.  It does not cover the four off-slice points (their coordinates are algebraic of high
degree; their Jordan type on ker L is certified separately, B36 and C1).
"""
import os, sys, time, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
import sympy as sp
from bhmap_defs import Model, g3, SP

def blk16(fn):
    Mx = sp.zeros(16, 16)
    for i in SP:
        for k in SP:
            Mx[4 * (i - 1):4 * i, 4 * (k - 1):4 * k] = fn(i, k)
    return Mx

def ok(flag, text):
    print(("PASS  " if flag else "FAIL  ") + text)
    return flag

def main():
    t0 = time.time()
    m = sp.sqrt(sp.Rational(823, 142944)); lam = 1 / sp.sqrt(2); q = lam * sp.sqrt(sp.Rational(2, 3)) * m
    S = Model(m, lam, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=q)
    xi = [sp.Rational(20, 99), 0, 1, 0]; r = sp.Rational(101, 99)
    S0i = S.S[0].inv()
    E = blk16(lambda i, k: sum((xi[j - 1] * (g3(i, j, k) - g3(0, i, j) * S0i * S.S[k]) for j in SP), sp.zeros(4, 4)))
    simp = lambda A: A.applyfunc(lambda x: sp.nsimplify(sp.expand(sp.simplify(x))))
    E = simp(E); M = simp(sp.Matrix(S.MMmat)); L = simp(sp.Matrix(S.Lsym(xi)))
    allok = True
    irr = [a for A in (E, M, L) for x in A for a in sp.sympify(x).atoms(sp.Pow) if a.exp.q != 1]
    allok &= ok(not irr and all(sp.sympify(x).is_number for A in (E, M, L) for x in A), "E, M, L have entries in Q(i)")
    allok &= ok(M.det() != 0, "det M != 0 (B = [M; 0] has no right kernel)")
    K = E.col_join(L); B = M.col_join(sp.zeros(4, 16)); T = K - r * B
    rk = T.rank(); allok &= ok(rk == 12, f"rank T(r) = {rk} (expected 12): dim ker T(r) = {16 - rk}, left kernel dim = {20 - rk}")
    W = sp.Matrix.hstack(*T.nullspace())
    U = sp.Matrix.hstack(*T.H.nullspace())
    L7 = simp(U.H * B * W)
    r7 = L7.rank(); allok &= ok(r7 == 2, f"Abalos L7 = U^H B W is {L7.rows} x {L7.cols} with rank {r7}: dim ker L7 = {L7.cols - r7} (expected 2)")
    kerL7 = L7.nullspace()
    for n, c in enumerate(kerL7):
        w = simp(W * c)
        aug = T.row_join(B * w)
        solv = aug.rank() == T.rank()
        allok &= ok(solv, f"chain {n + 1}: T(r) v = B w is solvable exactly (w != 0: {any(x != 0 for x in w)})")
        if solv:
            v, params = T.gauss_jordan_solve(B * w)
            v = v.subs({p: 0 for p in params})
            allok &= ok(simp(T * v - B * w) == sp.zeros(20, 1) and simp(L * v) == sp.zeros(4, 1) and simp(L * w) == sp.zeros(4, 1),
                        f"chain {n + 1}: residual T(r)v - Bw = 0, L v = 0, L w = 0 (exact)")
    # control: a kernel vector not in W ker L7
    span = sp.Matrix.hstack(*[W * c for c in kerL7])
    ctrl = None
    for j in range(W.cols):
        if sp.Matrix.hstack(span, W[:, j]).rank() > span.rank():
            ctrl = W[:, j]; break
    aug = T.row_join(B * ctrl)
    allok &= ok(aug.rank() > T.rank(), "control: for a kernel vector outside W ker L7, T(r) v = B w has NO solution")
    # reductions
    random.seed(43)
    hs = [("paper pi'=0", M.inv().row_join(sp.zeros(16, 4)))]
    for s in range(3):
        hs.append((f"random h #{s + 1}", sp.Matrix(16, 20, lambda a, b: sp.Rational(random.randint(-9, 9), random.randint(1, 7)))))
    for name, h in hs:
        hB = h * B
        if hB.det() == 0:
            print(f"SKIP  {name}: hB singular"); continue
        A = hB.inv() * (h * K); Ar = A - r * sp.eye(16)
        ranks = [Ar.rank(), (Ar ** 2).rank(), (Ar ** 3).rank()]
        allok &= ok(ranks == [12, 10, 10], f"{name}: rank (A_h - r)^j = {ranks} -> dim ker = {[16 - x for x in ranks]} (paper: 4, 6, 6)")
    print(f"C12 {'PASS' if allok else 'FAIL'}  ({time.time() - t0:.0f} s)  EXACT in Q(i), paper witness only")
    return 0 if allok else 1

if __name__ == "__main__":
    sys.exit(main())

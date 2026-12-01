# GEN43 check C11 (NUMERICAL; Claude-written 2026-11-29). SymPy + mpmath.
"""C11: Abalos's Theorem 7 test on the full 20 x 16 constrained principal symbol, and the Jordan chain behind it.

Abalos, "A necessary condition for strong hyperbolicity of general first order systems", JHDE 16(1) (2019) 193-221, doi:10.1142/S0219891619500073, arXiv:1707.05011.
His pencil is T(z) = K - zB, B the coefficient of the eigenvalue.  Here, after the algebraic elimination of psi_0,
    K = [E(xi) ; L(xi)] (20 x 16),  B = [M ; 0],  M = Gamma^{0ak} (16 x 16, invertible),
and a reduction is a z-independent 16 x 20 matrix h with hB invertible; the paper's reductions are h = M^{-1}[1, pi' C].
Theorem 7: with U a basis of the LEFT kernel of T(lambda_k) and W a basis of its RIGHT kernel at a real
characteristic value lambda_k, the matrix  L7 = U^H B W  having a right kernel violates a necessary condition for
strong hyperbolicity.  A right-kernel vector w of L7 is exactly a Jordan chain of the unreduced pencil:
T(r) w = 0 and B w in range T(r), i.e. T(r) v1 = B w for some v1.  Then for EVERY reduction h with hB invertible,
A = (hB)^{-1} h K satisfies (A - r) v1 = w, (A - r) w = 0, w != 0: a Jordan block at r (Theorem 6 in Abalos).
This script, at z = r = 1 + tau^2 and xi = xi'(tau):
  1. computes dim ker T(r), the singular values of L7 and dim ker L7 (the number of Jordan chains of length >= 2);
  2. builds the chain explicitly: w from ker L7, then v1 by least squares from T(r) v1 = B w, and reports the residual;
  3. checks that the paper's reduction (pi' = 0) and a random reduction h (random seed 43) both show the block,
     by the rank of (A - r) and (A - r)^2.
Points: the four certified points, the paper's witness (eps = 0, tau = 1/10), and controls (eps + 0.001; tau + 0.001).
NUMERICAL (60 digits); the certified (exact) input is that the four points and the witness carry a Jordan chain of
the paper's P inside ker L, which by the argument above already gives the chain of the unreduced pencil exactly.
"""
import os, sys, json, time, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free")); sys.path.insert(0, os.path.join(ROOT, "B1_persistence_checks"))
import mpmath as mp
import sympy as sp
from bhmap_defs import Model as SModel, g3, SP
import persist_common as pc
mp.mp.dps = 60
TOL = mp.mpf(10) ** -35

def blk16(fn):
    Mx = sp.zeros(16, 16)
    for i in SP:
        for k in SP:
            Mx[4 * (i - 1):4 * i, 4 * (k - 1):4 * k] = fn(i, k)
    return Mx

def build():
    m, lam, q = sp.symbols('m lam q', positive=True)
    xi = sp.symbols('x1:5')
    S = SModel(m, lam, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=q)
    S0i = S.S[0].inv()
    E = blk16(lambda i, k: sum((xi[j - 1] * (g3(i, j, k) - g3(0, i, j) * S0i * S.S[k]) for j in SP), sp.zeros(4, 4)))
    return sp.lambdify([m, lam, q] + list(xi), [E, S.MMmat, S.Lsym(list(xi))], modules="mpmath")

def nullspace(A, tol=TOL):
    """Right kernel of A (rows x cols) from the SVD; returns (basis as list of column vectors, singular values)."""
    U, Sg, V = mp.svd_c(A, full_matrices=True)
    s = [abs(Sg[i]) for i in range(len(Sg))]
    smax = max(s)
    cols = A.cols
    rank = sum(1 for x in s if x > tol * smax)
    basis = [mp.matrix([mp.conj(V[i, j]) for j in range(cols)]) for i in range(rank, cols)]
    return basis, s

def hmat(M):
    return M.H if hasattr(M, "H") else M.transpose_conj()

def rank(A, tol=TOL):
    s = [abs(x) for x in mp.svd_c(A, compute_uv=False)]
    return sum(1 for x in s if x > tol * max(s))

def analyse(f, eps, tau, hrand):
    mm = mp.sqrt(mp.mpf(823) / 142944); ll = 1 / mp.sqrt(2); qq = (1 + eps) * ll * mp.sqrt(mp.mpf(2) / 3) * mm
    r = 1 + tau * tau
    Ev, Mv, Lv = [mp.matrix(x.tolist()) for x in f(mm, ll, qq, 2 * tau, 0, 1 - tau * tau, 0)]
    T = mp.matrix(20, 16); B = mp.matrix(20, 16); K = mp.matrix(20, 16)
    for a in range(16):
        for b in range(16):
            T[a, b] = Ev[a, b] - r * Mv[a, b]; B[a, b] = Mv[a, b]; K[a, b] = Ev[a, b]
    for a in range(4):
        for b in range(16):
            T[16 + a, b] = Lv[a, b]; K[16 + a, b] = Lv[a, b]
    Wb, sT = nullspace(T)
    Ub, _ = nullspace(T.transpose_conj())
    k, p = len(Wb), len(Ub)
    W = mp.matrix(16, k); U = mp.matrix(20, p)
    for j, v in enumerate(Wb):
        for i in range(16): W[i, j] = v[i]
    for j, v in enumerate(Ub):
        for i in range(20): U[i, j] = v[i]
    L7 = U.transpose_conj() * B * W
    sL = sorted([abs(x) for x in mp.svd_c(L7, compute_uv=False)])
    kerL7, _ = nullspace(L7, tol=mp.mpf(10) ** -30)
    res = None
    if kerL7:
        w = W * kerL7[0]
        w = w / mp.norm(w)
        # least squares: T v1 = B w
        Ta = T.transpose_conj() * T
        rhs = T.transpose_conj() * (B * w)
        v1 = mp.lu_solve(Ta + mp.eye(16) * mp.mpf(10) ** -50, rhs)
        res = float(mp.norm(T * v1 - B * w) / mp.norm(B * w))
    out = {"eps": float(eps), "tau": float(tau), "dim_ker_T": k, "dim_left_ker_T": p,
           "L7_singular_values": [mp.nstr(x, 5) for x in sL], "dim_ker_L7": len(kerL7), "chain_residual": res}
    # reductions: paper-type (pi' = 0: h = [M^{-1}, 0]) and random h
    for label, h in (("paper_pi0", None), ("random_h", hrand)):
        if h is None:
            h = mp.matrix(16, 20)
            Mi = mp.inverse(Mv)
            for a in range(16):
                for b in range(16): h[a, b] = Mi[a, b]
        hB = h * B
        A = mp.inverse(hB) * (h * K)
        Ar = A - r * mp.eye(16)
        out[label] = {"rank(A-r)": rank(Ar), "rank((A-r)^2)": rank(Ar * Ar)}
    return out

def main():
    t0 = time.time()
    f = build()
    random.seed(43)
    hrand = mp.matrix(16, 20)
    for a in range(16):
        for b in range(20): hrand[a, b] = mp.mpf(random.randint(-9, 9)) / 7
    mu = mp.sqrt(mp.mpf(823) / 47648)
    pts = []
    for fpath in pc.b36_files():
        P = pc.load_point(fpath)
        P["ae"].refine(pc.Fraction(1, 10 ** 55)); iv = P["ae"].interval()
        th = (mp.mpf(iv.lo.numerator) / iv.lo.denominator + mp.mpf(iv.hi.numerator) / iv.hi.denominator) / 2
        pts.append((P["name"], th / mu, mp.mpf(P["tau"].numerator) / P["tau"].denominator))
    pts.append(("paper witness (eps = 0, tau = 1/10)", mp.mpf(0), mp.mpf(1) / 10))
    ctr = [(n + " CONTROL eps+0.001", e + mp.mpf("0.001"), t) for (n, e, t) in pts[:4]]
    ctr.append(("paper witness CONTROL tau = 1/10 + 1/1000", mp.mpf(0), mp.mpf(1) / 10 + mp.mpf(1) / 1000))
    out = []
    for name, e, t in pts + ctr:
        a = analyse(f, e, t, hrand); a["point"] = name; out.append(a)
        print(f"{name[:52]:52s} dimkerT={a['dim_ker_T']} leftker={a['dim_left_ker_T']} dimkerL7={a['dim_ker_L7']} "
              f"chain_res={'-' if a['chain_residual'] is None else format(a['chain_residual'], '.1e')} "
              f"paper: rk(A-r)={a['paper_pi0']['rank(A-r)']},rk((A-r)^2)={a['paper_pi0']['rank((A-r)^2)']}  "
              f"random h: {a['random_h']['rank(A-r)']},{a['random_h']['rank((A-r)^2)']}")
        print(f"    L7 singular values: {a['L7_singular_values']}")
    json.dump({"check": "C11 Abalos Theorem 7 test and explicit chain", "status": "NUMERICAL, Claude-run",
               "points": out, "seconds": round(time.time() - t0, 1)}, open(os.path.join(HERE, "c11_result.json"), "w"), indent=1)
    print(f"C11 DONE in {round(time.time() - t0, 1)} s (numerical)")

if __name__ == "__main__":
    main()

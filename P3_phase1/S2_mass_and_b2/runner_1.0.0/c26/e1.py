"""Engine E1 (Claude-written): ChatGPT's formulation on the full 16x16 operator, from the SymPy model bhmap_defs
(read-only), with python-flint arithmetic in Q(i)[theta]/(p) (p irreducible; FlintField).

Steps (v3 section 6, E1):
  1. P(xi) (16x16, via Model.Psym) and L(xi) (4x16, Model.Lsym); rank L = 4 exactly.
  2. Exact basis B of ker L over Q(i) (L depends only on xi); L B = 0, rank B = 12, all exact.
  3. T from P B = B T on a pivot row set (B_I invertible), then P B = B T verified exactly in full (16 x 12).
  4. Rank sequences of (T - r)^j and (T + r)^j; power traces tr(T^k), k = 1..12 (for X6 (iii)).
Parameters: lambda = mu/(sqrt6 m), q = (1+eps) mu/3, m^2 = 823/142944, b1 = 1, b2 = 1/3, pi' = 1/2; then
eps = theta/mu. Every monomial mu^a eps^b of d0*P must have a - b even (checked; else ERROR), so the entries are in
Q(i)[theta] with mu^(a-b) = w^((a-b)/2). Everything is scaled by d0 = det S^0 (nonzero at the point, checked).
Dimensions are asserted: P 16x16, L 4x16, B 16x12, T 12x12.
"""
from fractions import Fraction
import functools

import sympy as sp

from . import linalg as LA
from .fields import e1_field

MU, EPS = sp.symbols("mu epsilon")


@functools.lru_cache(maxsize=None)
def _model():
    import bhmap_defs as bd
    from . import common as C
    b2, m2 = C.S2_POINT if C.S2_POINT is not None else C.PAPER_POINT      # S2 (deviation log C-3)
    m = sp.sqrt(sp.Rational(m2.numerator, m2.denominator))
    lam = MU / (sp.sqrt(6) * m)
    q = (1 + EPS) * MU / 3
    Mo = bd.Model(m, lam, 1, sp.Rational(b2.numerator, b2.denominator), sp.Rational(1, 2), q=q)
    Mo.S = [x.applyfunc(lambda e: sp.expand(sp.radsimp(e))) for x in Mo.S]
    for x in Mo.S:
        for e in x:
            if not e.free_symbols <= {MU, EPS}:
                raise RuntimeError("S depends on more than (mu, eps)")
    return bd, Mo


@functools.lru_cache(maxsize=None)
def d0P_sym(xi):
    """d0 * P(xi) as a 16x16 matrix of polynomials in (mu, eps) over Q(i); d0 = det S^0."""
    bd, Mo = _model()
    d0 = sp.expand(Mo.S[0].det())
    P = Mo.Psym([sp.Rational(x) for x in xi])
    out = P.applyfunc(lambda e: sp.expand(sp.cancel(e * d0)))
    for e in out:
        if sp.denom(sp.together(e)).free_symbols:
            raise RuntimeError("d0*P not polynomial")
    return out, d0


def L_sym(xi):
    bd, Mo = _model()
    return Mo.Lsym([sp.Rational(x) for x in xi])


def to_theta(expr, w, slice_mut=False):
    """Polynomial in (mu, eps) over Q(i) -> (re coeffs, im coeffs) in theta, with eps = theta/mu, mu^2 = w.
    slice_mut (mutant M6 only): drop every eps-dependent monomial, i.e. use the slice model at an off-slice point."""
    re, im = {}, {}
    P = sp.Poly(sp.expand(expr), MU, EPS)
    for (a, b), c in P.terms():
        if slice_mut and b > 0:
            continue
        if (a - b) % 2:
            raise RuntimeError("parity violated: monomial mu^%d eps^%d" % (a, b))
        f = Fraction(w) ** ((a - b) // 2)
        cr, ci = sp.re(c), sp.im(c)
        re[b] = re.get(b, Fraction(0)) + Fraction(int(sp.Rational(cr).p), int(sp.Rational(cr).q)) * f
        im[b] = im.get(b, Fraction(0)) + Fraction(int(sp.Rational(ci).p), int(sp.Rational(ci).q)) * f
    n = max(list(re) + list(im) + [0])
    return [re.get(k, Fraction(0)) for k in range(n + 1)], [im.get(k, Fraction(0)) for k in range(n + 1)]


def qi(x):
    """Exact Gaussian rational -> (re, im) Fractions. No simplification heuristics (nsimplify is never used)."""
    a, b = sp.expand(x).as_real_imag()
    a, b = sp.Rational(a), sp.Rational(b)
    if not (a.is_Rational and b.is_Rational):
        raise ValueError(f"entry is not a Gaussian rational: {x}")
    return (Fraction(int(a.p), int(a.q)), Fraction(int(b.p), int(b.q)))


def ray_xi(tau):
    tau = Fraction(tau)
    return (2 * tau, Fraction(0), 1 - tau * tau, Fraction(0))


def rotate(xi, plane, t):
    """B14 convention: R = [[1-t^2, -2t], [2t, 1-t^2]]/(1+t^2) in the given (i, j) plane of xi (0-based)."""
    i, j = plane
    t = Fraction(t)
    c, s = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
    x = list(xi)
    x[i], x[j] = c * xi[i] - s * xi[j], s * xi[i] + c * xi[j]
    return tuple(x), (c, s)


def field_mat(F, M, w, slice_mut=False):
    return [[F.make(*to_theta(M[i, j], w, slice_mut)) for j in range(M.cols)] for i in range(M.rows)]


def qi_mat(F, M):
    return [[F.make([qi(M[i, j])[0]], [qi(M[i, j])[1]]) for j in range(M.cols)] for i in range(M.rows)]


def kerL_basis(xi):
    L = L_sym(xi)
    assert L.shape == (4, 16)
    rL = L.rank()
    ns = L.nullspace()
    B = sp.Matrix.hstack(*ns)
    return L, rL, B


def restricted(F, xi, w, mut=None):
    """Returns (T, checks, aux) with T = d0 * P|kerL in the basis B (12x12 over F).
    mut: None, or a planted bug M4 (P -> P^T), M5 (B from ker L^T), M6 (slice S at off-slice point),
    M7 (rank-11 basis), M8 (one entry of B perturbed after T is formed)."""
    checks = []
    L, rL, B = kerL_basis(xi)
    if mut == "M5":
        ns = L.T.nullspace()
        B = sp.Matrix.hstack(*ns) if ns else sp.zeros(4, 0)
    if mut == "M7":
        B = B[:, :11].row_join(B[:, 0])
    checks.append(("rank L = 4", rL == 4))
    checks.append(("B is 16x12", B.shape == (16, 12)))
    if B.shape != (16, 12):
        return None, checks, {}
    checks.append(("L B = 0 (exact)", (L * B).applyfunc(sp.expand) == sp.zeros(4, 12)))
    checks.append(("rank B = 12", B.rank() == 12))
    if not all(v for _, v in checks):
        return None, checks, {}
    d0P, d0 = d0P_sym(tuple(xi))
    assert d0P.shape == (16, 16)
    if mut == "M4":
        d0P = d0P.T
    Pf = field_mat(F, d0P, w, slice_mut=(mut == "M6"))
    Bf = qi_mat(F, B)
    PB = LA.matmul(F, Pf, Bf)                       # 16 x 12
    # pivot rows of B (a 12-row subset with B_I invertible), exactly over Q(i)
    _, piv = B.T.rref()
    rows = list(piv)
    checks.append(("12 pivot rows found", len(rows) == 12))
    BI = B.extract(rows, list(range(12)))
    BIinv = BI.inv()
    BIf = qi_mat(F, BIinv)
    PBI = [PB[i] for i in rows]
    T = LA.matmul(F, BIf, PBI)                      # 12 x 12
    if mut == "M8":
        Bf = [list(r) for r in Bf]
        Bf[0][0] = F.add(Bf[0][0], F.one())
    BT = LA.matmul(F, Bf, T)
    checks.append(("P B = B T exactly (16x12)", all(F.iszero(F.sub(PB[i][j], BT[i][j])) for i in range(16) for j in range(12))))
    checks.append(("T is 12x12", len(T) == 12 and len(T[0]) == 12))
    d0t = to_theta(d0, w)
    D0 = F.make(*d0t)
    checks.append(("d0 != 0 at the point", not F.iszero(D0)))
    return T, checks, {"Pf": Pf, "Bf": Bf, "D0": D0, "B": B, "L": L}


def rank_seq(F, Bm, n=12):
    rho = [n]
    Pw = Bm
    for _ in range(n + 1):
        rho.append(LA.rank(F, Pw))
        if rho[-1] == rho[-2]:
            break
        Pw = LA.matmul(F, Pw, Bm)
    return rho


def power_traces(F, T, k=12):
    out, Pw = [], T
    for _ in range(k):
        out.append(LA.trace(F, Pw))
        Pw = LA.matmul(F, Pw, T)
    return out


def run_point(pt, xi=None, traces=False, mut=None):
    w, tau = Fraction(pt["w"]), Fraction(pt["tau"])
    F = e1_field([Fraction(c) for c in pt["p"]])
    xi = xi or ray_xi(tau)
    r2 = sum(Fraction(x) ** 2 for x in xi)
    r = 1 + tau * tau
    if r * r != r2:
        raise RuntimeError("|xi| != r")
    T, checks, aux = restricted(F, xi, w, mut=mut)
    if T is None or not all(v for _, v in checks):
        return {"checks": checks, "aborted": True}
    D0 = aux["D0"]
    rD0 = F.mul(F.make([r]), D0)
    Bp = LA.sub_scalar_identity(F, T, rD0)
    Bn = LA.sub_scalar_identity(F, T, F.neg(rD0))
    out = {"checks": checks, "ranks_plus_r": rank_seq(F, Bp), "ranks_minus_r": rank_seq(F, Bn)}
    if traces:
        out["_traces"] = power_traces(F, T)
        out["_F"] = F
    out["_aux"] = aux
    out["_T"] = T
    return out


def rotation_identity(pt, plane, t=Fraction(1, 2)):
    """X6 (i): B14's similarity at the point, exactly: P(R xi) (R (x) S) = (R (x) S) P(xi), and
    L(R xi) (R (x) S) = (1 + t^2)^-? S L(xi) up to a nonzero rational factor (checked as proportionality)."""
    bd, Mo = _model()
    w, tau = Fraction(pt["w"]), Fraction(pt["tau"])
    xi = ray_xi(tau)
    xr, (c, s) = rotate(xi, plane, t)
    i, j = plane
    R = sp.eye(4)
    R[i, i], R[i, j], R[j, i], R[j, j] = sp.Rational(c), -sp.Rational(s), sp.Rational(s), sp.Rational(c)
    Sn = sp.eye(4) - sp.Rational(t) * bd.G[i + 1] * bd.G[j + 1]
    Sh = sp.kronecker_product(R, Sn)
    F = e1_field([Fraction(cc) for cc in pt["p"]])
    P0, _ = d0P_sym(tuple(xi))
    P1, _ = d0P_sym(tuple(xr))
    lhs = P1 * Sh
    rhs = Sh * P0
    diff = (lhs - rhs).applyfunc(sp.expand)
    Fd = field_mat(F, diff, w)
    ok1 = all(F.iszero(x) for row in Fd for x in row)
    L0, L1 = L_sym(xi), L_sym(xr)
    A, Bq = (L1 * Sh).applyfunc(sp.expand), (Sn * L0).applyfunc(sp.expand)
    ratio = None
    ok2 = True
    for a, b in zip(A, Bq):
        if b == 0:
            ok2 &= (a == 0)
        else:
            q = sp.simplify(sp.expand(a) / sp.expand(b))
            ratio = q if ratio is None else ratio
            ok2 &= (q == ratio)
    return {"plane": list(plane), "t": "1/2", "xi_rot": [str(x) for x in xr],
            "P(Rxi) Shat = Shat P(xi) (exact, in Q(i)[theta]/(p))": ok1,
            "L(Rxi) Shat proportional to S L(xi)": bool(ok2 and ratio is not None and ratio != 0),
            "ratio": str(ratio)}, xr

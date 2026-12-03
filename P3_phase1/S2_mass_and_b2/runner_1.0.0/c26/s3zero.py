"""GEN43 Paper 3, stage S3-0 (pre-registration v9, section 2): regression, identities, the Yhat derivation, the
basis intertwiner and the structure re-derivation. Claude-written 2026-12-01.

Exact arithmetic only. The field K = Q(i, sqrt3, m), m^2 = 823/142944 (S3 v9 section 2.1) is represented by
KEL: a dict {(a, b): Gaussian rational} over the basis sqrt3^a m^b, a, b in {0, 1}. SymPy expressions are built
with two plain symbols S3 and MM standing for sqrt3 and m and reduced modulo S3^2 - 3 and MM^2 - 823/142944.
The E1 model is evaluated with m = MM and lam = S3/sqrt6, so that lam*c1 = i*S3/16 = i*mu/(16 m) at the witness
(mu = sqrt3*m), and q is kept as a symbol (it must not enter the first-derivative cancellation condition).
"""
from fractions import Fraction
import sys

import sympy as sp

from . import model_c as MC

S3, MM, QS = sp.symbols("S3 MM q")
CSYM = sp.Symbol("c")
M2 = Fraction(823, 142944)
GRID = [Fraction(-1), Fraction(-2, 3), Fraction(-1, 2), Fraction(-1, 3), Fraction(-1, 4), Fraction(-1, 6), Fraction(0),
        Fraction(1, 3), Fraction(1)]
DEV = [Fraction(-2, 7), Fraction(1, 5)]
C0 = Fraction(-1, 3)


def R_(x):
    x = Fraction(x)
    return sp.Rational(x.numerator, x.denominator)


# ============================================================================ the field K

def gq(x):
    """SymPy Gaussian rational -> (Fraction re, Fraction im); raises if not exact Gaussian rational."""
    a, b = sp.expand(x).as_real_imag()
    if not (a.is_Rational and b.is_Rational):
        raise ValueError(f"not a Gaussian rational: {x}")
    return (Fraction(int(a.p), int(a.q)), Fraction(int(b.p), int(b.q)))


def to_K(expr):
    """Polynomial in S3, MM over Q(i) -> KEL {(a,b): (re, im)} reduced mod S3^2-3, MM^2-m2. Raises on other symbols."""
    e = sp.expand(expr)
    if e == 0:
        return {}
    P = sp.Poly(e, S3, MM)
    out = {}
    for (a, b), cf in P.terms():
        f = Fraction(3) ** (a // 2) * M2 ** (b // 2)
        k = (a % 2, b % 2)
        re, im = gq(cf)
        o = out.get(k, (Fraction(0), Fraction(0)))
        out[k] = (o[0] + re * f, o[1] + im * f)
    return {k: v for k, v in out.items() if v != (0, 0)}


def k_iszero(a):
    return not any(v != (0, 0) for v in a.values())


def k_add(a, b, s=(Fraction(1), Fraction(0))):
    """a + s*b with s a Gaussian rational."""
    out = dict(a)
    for k, (br, bi) in b.items():
        pr, pi = br * s[0] - bi * s[1], br * s[1] + bi * s[0]
        o = out.get(k, (Fraction(0), Fraction(0)))
        out[k] = (o[0] + pr, o[1] + pi)
    return {k: v for k, v in out.items() if v != (0, 0)}


def k_scale(a, s):
    return k_add({}, a, s)


def k_json(a):
    return {f"S3^{k[0]} m^{k[1]}": [str(v[0]), str(v[1])] for k, v in sorted(a.items())}


def degree_check():
    """[K : Q(i)] = 4: m^2 = 823/142944 is not of the form (u + v sqrt3)^2 with u, v in Q(i). Exact: the square class
    of 823/142944 in Q* is 823*142944 = 2^5*3*823*1489 -> squarefree part 2*3*823*1489; the squares of Q(i, sqrt3)
    that lie in Q are exactly the rationals whose squarefree part is in {1, -1, 3, -3}."""
    n = 823 * 142944
    sf = 1
    for p, e in sp.factorint(n).items():
        if e % 2:
            sf *= p
    ok3 = sf not in (1, 3)                          # sqrt3 itself is not a square class issue: 3 is not a square in Q(i)
    # and 3 is not a square in Q(i): its squarefree part 3 is not in {1, -1}
    return {"squarefree_part_of_m2": sf, "m_not_in_Q(i,sqrt3)": ok3 and sf not in (-1, -3), "3_not_square_in_Q(i)": True}


# ============================================================================ helpers on Gaussian rationals

def gz(x):
    return x[0] == 0 and x[1] == 0


def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def gsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def ginv(x):
    d = x[0] * x[0] + x[1] * x[1]
    return (x[0] / d, -x[1] / d)


GZ = (Fraction(0), Fraction(0))
G1 = (Fraction(1), Fraction(0))


# ============================================================================ E1 models

def e1_frozen(params="K"):
    import bhmap_defs as bd
    Mcls = getattr(bd, "FROZEN_MODEL", bd.Model)
    if params == "K":
        return Mcls(MM, S3 / sp.sqrt(6), 1, sp.Rational(1, 3), sp.Rational(1, 2), q=QS)
    return Mcls(sp.sqrt(sp.Rational(823, 142944)), 1 / sp.sqrt(2), 1, sp.Rational(1, 3), sp.Rational(1, 2),
                q=sp.Symbol("q", real=True))


def e1_c(c, params="K", yform="proposed", mutant=None):
    E = MC.make_E1C(c, yform=yform, _mutant=mutant)
    if params == "K":
        return E(MM, S3 / sp.sqrt(6), 1, sp.Rational(1, 3), sp.Rational(1, 2), q=QS)
    return E(sp.sqrt(sp.Rational(823, 142944)), 1 / sp.sqrt(2), 1, sp.Rational(1, 3), sp.Rational(1, 2),
             q=sp.Symbol("q", real=True))


def mat_eq(A, B):
    return all(sp.expand(sp.radsimp(a - b)) == 0 for a, b in zip(A, B))


# ============================================================================ S3-0b item 1: regression at c = -1/3

def regression_e1():
    out = {}
    for params in ("K", "witness"):
        Fz = e1_frozen(params)
        Ec = e1_c(C0, params)
        out[params] = {"X_equal": all(mat_eq(Ec.X[a], Fz.X[a]) for a in range(5)),
                       "Y_equal": all(mat_eq(Ec.Y[a], Fz.Y[a]) for a in range(5)),
                       "S_equal": all(mat_eq(Ec.S[r], Fz.S[r]) for r in range(5))}
    return out


def frozen_X_e2():
    """Run the FROZEN g5.Model constructor and capture its local X (sys.settrace; no copy of the code is used)."""
    from gen43_trackb.mv import g5 as G
    cap = {}

    def tr(frame, ev, arg):
        if frame.f_code is G.Model.__init__.__code__:
            if ev == "return":
                cap["X"] = frame.f_locals["X"]
            return tr
        return None
    old = sys.gettrace()
    sys.settrace(tr)
    try:
        Mf = G.Model("ray", 1, Fraction(1, 3), M2)
    finally:
        sys.settrace(old)
    return Mf, cap["X"]


def gmat_eq(A, B):
    return all((A[i][j] - B[i][j]).is_zero() for i in range(len(A)) for j in range(len(A[0])))


def regression_e2(mutant=None):
    Mf, Xf = frozen_X_e2()
    Mc = MC.make_model_c(C0, _mutant=mutant)
    return {"X_equal": all(gmat_eq(Xf[a], Mc.X_c[a]) for a in range(5)),
            "S_equal": all(gmat_eq(Mf.S_base[r], Mc.S_base[r]) for r in range(5)),
            "d0_equal": (Mf.d0_base - Mc.d0_base).is_zero()}


# ============================================================================ S3-0b item 3: generic-c identity

def identity_e2(c, mutant=None):
    """X_A(c) - X_A(-1/3) = lam c1 (c + 1/3) Gamma_A Fs exactly (E2, GPoly). Expected side built from g5's GAMMA."""
    from gen43_trackb.mv import g5 as G
    from gen43_trackb.mv.gpoly import mconst, mscale
    _, Xf = frozen_X_e2()
    Mc = MC.make_model_c(c, _mutant=mutant)
    n = Mc.n
    F = [[Fraction(0)] * 5 for _ in range(5)]
    F[1][2], F[2][1], F[3][4], F[4][3] = Fraction(1), Fraction(-1), Fraction(1, 3), Fraction(-1, 3)
    Fs = G.Z4
    for a in range(5):
        for b in range(5):
            if F[a][b]:
                Fs = G._cadd(Fs, G._cs(G._cm(G.GAMMA[a], G.GAMMA[b]), G._c(F[a][b])))
    lamc1 = Mc.V["lt"].scale(Fraction(1, 16)).scale(G.I1)
    ok = True
    for a in range(5):
        Gl = G._cs(G.GAMMA[a], G._c(G.ETA[a]))
        exp = mscale(mconst(n, G._cm(Gl, Fs)), lamc1.scale(Fraction(c) - C0))
        diff = [[Mc.X_c[a][i][j] - Xf[a][i][j] for j in range(4)] for i in range(4)]
        ok &= gmat_eq(diff, exp)
    return ok


def identity_e1(c, mutant=None):
    """X(c) - X(-1/3) = lam c1 (c + 1/3) Gamma_A Fs and Y(c) - Y(-1/3) = lam c1 (c + 1/3) Fs Gamma_A (E1, SymPy)."""
    import bhmap_defs as bd
    Fz = e1_frozen("K")
    cc = c if isinstance(c, sp.Symbol) else R_(c)
    Ec = e1_c(c, "K", mutant=mutant)
    lamc1 = sp.I * S3 / 16
    Fs = sum((Fz.F[a, b] * bd.G[a] * bd.G[b] for a in range(5) for b in range(5)), bd.Z)
    okx = oky = True
    for a in range(5):
        Gl = bd.eta[a] * bd.G[a]
        okx &= mat_eq(Ec.X[a] - Fz.X[a], lamc1 * (cc + sp.Rational(1, 3)) * Gl * Fs)
        oky &= mat_eq(Ec.Y[a] - Fz.Y[a], lamc1 * (cc + sp.Rational(1, 3)) * Fs * Gl)
    return {"X": bool(okx), "Y": bool(oky)}


# ============================================================================ S3 v9 2.1: the Yhat derivation

def ysyms():
    return [sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"y{A}_{i}{j}")) for A in range(5)]


def yhat_equations(c):
    """Route 1. Expand (D + Yhat)_A R^A with X = X(c) (c a Rational or the symbol c), Yhat = 80 unknowns, generic psi;
    check that no second derivative survives; collect the coefficient of every first derivative, rewrite cot/sin/cos
    as in bhmap_defs.vanishes_on_chart (S_i, C_i; reduced mod C_i^2 + S_i^2 - 1), and split by monomial.
    Returns (rows, second_derivatives_left, q_appears). Each row: (spinor row, derivative, monomial, den, expr)."""
    import bhmap_defs as bd
    Mo = e1_c(c, "K", yform=ysyms())
    psi = bd.generic_psi()
    dv = Mo.div(Mo.R(psi)).applyfunc(sp.expand)
    ders = set().union(*[e.atoms(sp.Derivative) for e in dv])
    second = [d for d in ders if sum(n for _, n in d.variable_count) >= 2]
    first = sorted([d for d in ders if sum(n for _, n in d.variable_count) == 1], key=str)
    rows = []
    for i in range(4):
        for d in first:
            co = dv[i].coeff(d)
            if co == 0:
                continue
            ex = sp.expand(bd.to_poly_trig(co))
            num, den = sp.fraction(sp.together(ex))
            num = sp.expand(num)
            num = sp.rem(sp.rem(num, bd.C1 ** 2 + bd.S1 ** 2 - 1, bd.C1), bd.C2 ** 2 + bd.S2 ** 2 - 1, bd.C2)
            P = sp.Poly(sp.expand(num), bd.C1, bd.S1, bd.C2, bd.S2)
            for mon, cf in P.terms():
                rows.append((i, str(d), mon, str(den), sp.expand(cf)))
    q_in = any(QS in r[4].free_symbols for r in rows)
    return rows, [str(d) for d in second], q_in


def split_rows(rows):
    """rows -> (M over Q(i) as Gaussian tuples, b0, b1 as KELs) with M y = b0 + c b1 (c-affine is checked)."""
    ys = [s for Y in ysyms() for s in Y]
    M, B0, B1 = [], [], []
    for r in rows:
        e = r[4]
        lin = [e.coeff(s) for s in ys]
        const = sp.expand(e - sum(l * s for l, s in zip(lin, ys)))
        for l in lin:
            if l.free_symbols:
                raise RuntimeError("coefficient of an unknown is not a constant")
        M.append([gq(l) for l in lin])
        b = sp.expand(-const)
        P = sp.Poly(b, CSYM) if CSYM in b.free_symbols else None
        if P is not None and P.degree() > 1:
            raise RuntimeError("b is not affine in c")
        b1 = P.coeff_monomial(CSYM) if P is not None else sp.Integer(0)
        b0 = sp.expand(b - b1 * CSYM)
        B0.append(to_K(b0))
        B1.append(to_K(b1))
    return M, B0, B1


def eliminate(M, B0, B1):
    """Gauss-Jordan over Q(i) on M (exact Fractions), applying the same row operations to b0, b1 (KELs) and to an
    identity block E (so E M = U and every residual row k >= rank has E[k] M = 0). Returns pivots, residuals, E."""
    m, n = len(M), len(M[0])
    A = [list(r) for r in M]
    b0 = [dict(x) for x in B0]
    b1 = [dict(x) for x in B1]
    E = [[G1 if i == j else GZ for j in range(m)] for i in range(m)]
    piv = []
    r = 0
    for col in range(n):
        p = next((i for i in range(r, m) if not gz(A[i][col])), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        b0[r], b0[p] = b0[p], b0[r]
        b1[r], b1[p] = b1[p], b1[r]
        E[r], E[p] = E[p], E[r]
        pv = A[r][col]
        piv.append({"col": col, "pivot": [str(pv[0]), str(pv[1])]})
        iv = ginv(pv)
        A[r] = [gmul(x, iv) for x in A[r]]
        E[r] = [gmul(x, iv) for x in E[r]]
        b0[r] = k_scale(b0[r], iv)
        b1[r] = k_scale(b1[r], iv)
        for i in range(m):
            if i != r and not gz(A[i][col]):
                f = A[i][col]
                A[i] = [gsub(x, gmul(f, y)) for x, y in zip(A[i], A[r])]
                E[i] = [gsub(x, gmul(f, y)) for x, y in zip(E[i], E[r])]
                nf = (-f[0], -f[1])
                b0[i] = k_add(b0[i], b0[r], nf)
                b1[i] = k_add(b1[i], b1[r], nf)
        r += 1
    rank = r
    residuals = [(k, b0[k], b1[k]) for k in range(rank, m)]
    sol0 = {piv[i]["col"]: b0[i] for i in range(rank)}
    sol1 = {piv[i]["col"]: b1[i] for i in range(rank)}
    return {"rank": rank, "pivots": piv, "residuals": residuals, "E": E, "sol0": sol0, "sol1": sol1, "n": n}


def residual_at(res, c):
    """r_k(c) = r0_k + c r1_k as a KEL."""
    _, r0, r1 = res
    return k_add(r0, r1, (Fraction(c), Fraction(0)))


def residual_roots(res):
    """Zero set of r0 + c r1 (c rational): 'all' if both zero, [] if none, else the unique root if it is rational."""
    _, r0, r1 = res
    if k_iszero(r1):
        return "all" if k_iszero(r0) else []
    # r0 + c r1 = 0  <=> r0 = -c r1 componentwise in the basis; c must be the same rational in every component
    cands = set()
    for k in set(r0) | set(r1):
        a = r0.get(k, GZ)
        b = r1.get(k, GZ)
        if gz(b):
            if not gz(a):
                return []
            continue
        q = gmul((-a[0], -a[1]), ginv(b))
        if q[1] != 0:
            return []
        cands.add(q[0])
    if len(cands) == 1:
        return [cands.pop()]
    return []


def y_from_solution(el, c):
    """The unique solution (rank 80 = number of unknowns) at c, as 5 SymPy 4x4 matrices in S3, MM."""
    vals = []
    for col in range(el["n"]):
        kel = k_add(el["sol0"][col], el["sol1"][col], (Fraction(c), Fraction(0)))
        ex = sum(((R_(v[0]) + sp.I * R_(v[1])) * S3 ** k[0] * MM ** k[1] for k, v in kel.items()), sp.Integer(0))
        vals.append(ex)
    return [sp.Matrix(4, 4, vals[16 * A:16 * A + 16]) for A in range(5)]


def certificate(el, M, B0, B1, c):
    """Inconsistency certificate at c: a row y of E with y M = 0 (re-verified from M) and y b(c) != 0."""
    for k, r0, r1 in el["residuals"]:
        val = k_add(r0, r1, (Fraction(c), Fraction(0)))
        if k_iszero(val):
            continue
        y = el["E"][k]
        yM_zero = all(gz(sumg(gmul(y[i], M[i][j]) for i in range(len(M)))) for j in range(len(M[0])))
        yb = {}
        for i in range(len(M)):
            if gz(y[i]):
                continue
            yb = k_add(yb, k_add(B0[i], B1[i], (Fraction(c), Fraction(0))), y[i])
        return {"row": k, "y_nonzero_entries": {str(i): [str(y[i][0]), str(y[i][1])] for i in range(len(y)) if not gz(y[i])},
                "yM_zero": yM_zero, "yb": k_json(yb), "yb_nonzero": not k_iszero(yb)}
    return None


def sumg(it):
    s = GZ
    for x in it:
        s = (s[0] + x[0], s[1] + x[1])
    return s


# ============================================================================ the independent checker for (M, b)

def checker_rows(c_list, points=None):
    """Independent rebuild of the first-derivative coefficients by TEST FUNCTIONS (no Derivative extraction, no
    runner code): the frozen bhmap_defs.Model with its X overwritten by the checker's OWN X(c) (built here from the
    S3 v9 1.1 inputs) and Y by the 80 unknowns. For psi = (x_k - x0_k) in one component p_rs and 0 elsewhere,
    (D + Yhat)_A R^A at x0 is exactly the coefficient of d_k p_rs at x0 (zeroth-order terms vanish at x0, there are
    no second derivatives of a linear function). Done with c symbolic, then specialised."""
    import bhmap_defs as bd
    Mcls = getattr(bd, "FROZEN_MODEL", bd.Model)
    Mo = Mcls(MM, S3 / sp.sqrt(6), 1, sp.Rational(1, 3), sp.Rational(1, 2), q=QS)
    G, eta = bd.G, bd.eta
    Fs = sp.zeros(4, 4)
    Fm = {(1, 2): 1, (2, 1): -1, (3, 4): sp.Rational(1, 3), (4, 3): -sp.Rational(1, 3)}
    for (a, b), v in Fm.items():
        Fs += v * G[a] * G[b]
    lamc1 = sp.I * S3 / 16
    Mo.X = [-(MM / 3) * eta[a] * G[a] + lamc1 * (Fs * eta[a] * G[a] + CSYM * eta[a] * G[a] * Fs) for a in range(5)]
    Mo.Y = ysyms()
    points = points or [(0, sp.pi / 2, 0, sp.pi / 2, 0), (0, sp.pi / 3, sp.Rational(1, 5), 2 * sp.pi / 3, 0)]
    out = {}
    for x0 in points:
        sub = dict(zip(bd.COORDS, x0))
        for r in range(5):
            for s in range(4):
                for k, xk in enumerate(bd.COORDS):
                    psi = [sp.zeros(4, 1) for _ in range(5)]
                    psi[r][s] = xk - x0[k]
                    v = Mo.div(Mo.R(psi))
                    vals = [sp.expand(sp.radsimp(e.subs(sub))).subs(sp.sqrt(3), S3) for e in v]
                    out[(str(x0), r, s, str(xk))] = vals
    return out, points


# ============================================================================ route 2 diagnostics

def conj_diagnostics(c):
    """Route 2 (diagnostics only; decide nothing): does the proposed Y(c) equal eta*G0 X^dag G0^-1, eta*C X^T C^-1,
    or eta*G0 (C X^T C^-1)^dag G0^-1, eta in {1,-1,i,-i}? Witness numbers (m real); c real."""
    import bhmap_defs as bd
    if isinstance(c, sp.Symbol):
        c = sp.Symbol(c.name, real=True)            # c is real; X^dagger must not conjugate it
    Ec = e1_c(c, "witness")
    G = bd.G
    G0, G0i = G[0], G[0].inv()
    # charge conjugation: C with C G^A C^-1 = s (G^A)^T for all A, s = +1 or -1
    Cs = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"k{i}{j}"))
    found = {}
    for s in (1, -1):
        eqs = []
        for A in range(5):
            eqs += list(Cs * G[A] - s * G[A].T * Cs)
        sol = sp.solve(eqs, list(Cs), dict=True)
        if sol:
            Cm = Cs.subs(sol[0])
            free = sorted(Cm.free_symbols, key=str)
            if free:
                Cm = Cm.subs({f: (1 if i == 0 else 0) for i, f in enumerate(free)})
            if Cm.det() != 0:
                found[s] = Cm
    res = {}
    for name, fn in (("dirac", lambda X: G0 * X.H * G0i),):
        res[name] = _match(Ec, fn)
    for s, Cm in found.items():
        Ci = Cm.inv()
        res[f"charge(s={s})"] = _match(Ec, lambda X: Cm * X.T * Ci)
        res[f"combined(s={s})"] = _match(Ec, lambda X: G0 * (Cm * X.T * Ci).H * G0i)
    return res


def _match(Ec, fn):
    for eta in (1, -1, sp.I, -sp.I):
        if all(mat_eq(Ec.Y[a], eta * fn(Ec.X[a])) for a in range(5)):
            return str(eta)
    return None


# ============================================================================ divergence identity 2(c)

def divergence_identity(c, Y):
    """(D + Yhat)_A R^A - S^rho psi_rho vanishes on the chart V' (bhmap_defs.vanishes_on_chart), with Yhat = Y."""
    import bhmap_defs as bd
    Mo = e1_c(c, "K", yform=Y)
    psi = bd.generic_psi()
    lhs = Mo.div(Mo.R(psi))
    rhs = sum((Mo.S[r] * psi[r] for r in range(5)), sp.zeros(4, 1))
    return all(bd.vanishes_on_chart(sp.expand(a - b)) for a, b in zip(lhs, rhs))


# ============================================================================ L independence

def L_independent(c):
    """E1: Lsym(xi) of the c-model equals the frozen one (symbolic ray xi). E2: M.L(v) of ModelC(c) equals frozen."""
    import bhmap_defs as bd
    from gen43_trackb.mv import g5_claims as GC
    tau = sp.Symbol("tau")
    xi = [2 * tau, 0, 1 - tau ** 2, 0]
    ok1 = (e1_c(c, "K").Lsym(xi) - e1_frozen("K").Lsym(xi)).applyfunc(sp.expand) == sp.zeros(4, 16)
    Mf, _ = frozen_X_e2()
    Mc = MC.make_model_c(c)
    Lf, Lc = Mf.L(Mf.covector()), Mc.L(Mc.covector())
    ok2 = gmat_eq(Lf, Lc)
    return bool(ok1 and ok2)


# ============================================================================ S3-0b item 4: the basis intertwiner

W_WIT = Fraction(823, 47648)


def _fl2g(a):
    def one(p):
        cs = p.coeffs()
        if len(cs) > 1:
            raise RuntimeError("non-constant after reduction")
        return Fraction(int(cs[0].p), int(cs[0].q)) if cs else Fraction(0)
    return (one(a[0]), one(a[1]))


def _up2g(e):
    def one(p):
        p = list(p)
        while p and p[-1] == 0:
            p.pop()
        if len(p) > 1:
            raise RuntimeError("non-constant after reduction")
        return Fraction(p[0]) if p else Fraction(0)
    return (one(e[0]), one(e[1]))


def _gm(A, B):
    return [[sumg(gmul(A[i][k], B[k][j]) for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _grank(A):
    A = [list(r) for r in A]
    m, n = len(A), len(A[0])
    r = 0
    for col in range(n):
        p = next((i for i in range(r, m) if not gz(A[i][col])), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        iv = ginv(A[r][col])
        A[r] = [gmul(x, iv) for x in A[r]]
        for i in range(m):
            if i != r and not gz(A[i][col]):
                f = A[i][col]
                A[i] = [gsub(x, gmul(f, y)) for x, y in zip(A[i], A[r])]
        r += 1
    return r


def _gdet(A):
    A = [list(r) for r in A]
    n = len(A)
    d = G1
    for col in range(n):
        p = next((i for i in range(col, n) if not gz(A[i][col])), None)
        if p is None:
            return GZ
        if p != col:
            A[col], A[p] = A[p], A[col]
            d = (-d[0], -d[1])
        d = gmul(d, A[col][col])
        iv = ginv(A[col][col])
        for i in range(col + 1, n):
            if not gz(A[i][col]):
                f = gmul(A[i][col], iv)
                A[i] = [gsub(x, gmul(f, y)) for x, y in zip(A[i], A[col])]
    return d


def intertwiner(ctx, tau, theta, mut=None):
    """At the rational point (tau, theta) of the witness ray: E1's basis B of ker L (SymPy nullspace) and E2's
    kernel chart K (verifier _chart). Checks (o) rank L = 4 on both sides, L B = L K = 0 with both engines' L,
    rank B = rank K = 12; (i) S from B = K S; (ii) B = K S in full; (iii) det S != 0; (iv) T_E2 S = S T_E1, with
    T_E1 = d0 P|B (E1) and T_E2 = d0 A (E2, the verifier's At). mut "P-M8": K replaced by K G (G invertible) after S
    is formed, i.e. a different valid basis of ker L without updating S."""
    from . import e1 as E1
    from .e2 import matrices
    from gen43_trackb.mv.g5_claims import _chart
    tau, theta = Fraction(tau), Fraction(theta)
    pt = {"w": str(W_WIT), "tau": str(tau), "p": [str(-theta), "1"], "interval": [str(theta), str(theta)]}
    F = E1.e1_field([-theta, Fraction(1)])
    T1f, checks1, aux = E1.restricted(F, E1.ray_xi(tau), W_WIT)
    if T1f is None:
        return {"ok": False, "why": "E1 restricted failed", "checks": checks1}
    T1 = [[_fl2g(x) for x in row] for row in T1f]
    Bm = [[gq(aux["B"][i, j]) for j in range(12)] for i in range(16)]
    L1m = [[gq(aux["L"][i, j]) for j in range(16)] for i in range(4)]
    ae, cm, Am, D0 = matrices(ctx, pt)
    T2 = [[_up2g(e) for e in row] for row in Am]
    V = ctx.V
    v, L2g, _L1, delta, K = _chart(ctx.M)

    def ev(e):
        re, im = V["_to_theta"](ctx.M.to_ray(e), W_WIT, tau)
        if len(re) > 1 or len(im) > 1:
            if any(re[1:]) or any(im[1:]):
                raise RuntimeError("chart entry depends on theta")
        return (Fraction(re[0]) if re else Fraction(0), Fraction(im[0]) if im else Fraction(0))
    Km = [[ev(e) for e in row] for row in K]
    L2m = [[ev(e) for e in row] for row in L2g]
    o = {"rank L (E1) = 4": _grank(L1m) == 4, "rank L (E2) = 4": _grank(L2m) == 4,
         "L B = 0 (E1 L)": all(gz(x) for r in _gm(L1m, Bm) for x in r),
         "L K = 0 (E2 L)": all(gz(x) for r in _gm(L2m, Km) for x in r),
         "L B = 0 (E2 L)": all(gz(x) for r in _gm(L2m, Bm) for x in r),
         "L K = 0 (E1 L)": all(gz(x) for r in _gm(L1m, Km) for x in r),
         "rank B = 12": _grank(Bm) == 12, "rank K = 12": _grank(Km) == 12}
    # (i) B = K S: rows 4..15 of K are delta*I
    dl = Km[4][0] if False else Km[4][0]
    dval = Km[4 + 0][0]
    if not all((Km[4 + i][j] == dval) if i == j else gz(Km[4 + i][j]) for i in range(12) for j in range(12)):
        return {"ok": False, "why": "chart rows 4..15 are not delta*I", "o": o}
    di = ginv(dval)
    S = [[gmul(Bm[4 + i][j], di) for j in range(12)] for i in range(12)]
    if mut == "P-M8":
        Gs = [[G1 if i == j else GZ for j in range(12)] for i in range(12)]
        Gs[0][1] = G1
        Km = _gm(Km, Gs)
    KS = _gm(Km, S)
    ii = all(KS[i][j] == Bm[i][j] for i in range(16) for j in range(12))
    dS = _gdet(S)
    lhs, rhs = _gm(T2, S), _gm(S, T1)
    resid_zero = all(lhs[i][j] == rhs[i][j] for i in range(12) for j in range(12))
    ok = all(o.values()) and ii and not gz(dS) and resid_zero
    return {"ok": ok, "point": {"tau": str(tau), "theta": str(theta)}, "o": o, "B_eq_KS": ii,
            "det_S": [str(dS[0]), str(dS[1])], "residual_zero": resid_zero, "E1_checks": [(a, bool(b)) for a, b in checks1],
            "S": [[[str(x[0]), str(x[1])] for x in r] for r in S]}


# ============================================================================ S3-0c: structure re-derivation

def _certlike(extra):
    from gen43_trackb.mv import g5 as G
    o = {"mode": "ray", "model": {"b1": "1", "b2": "1/3", "m2": "823/142944"}}
    o.update(extra)
    return {"objects": o, "variables": {"names": list(G.RAY_VARS), "branch": "lam=+sqrt(lam2) > 0 <=> mu > 0"}}


def structure(compare_pinned=False):
    """B07, B08, B09 re-derived with the verifier's own handlers on the INSTALLED model (ModelC(c)), with Qhat_c
    computed here: det(x d0 - d0 A_11) = d0^3 Qhat_c (exact division), then g_c = Qhat_c(r). compare_pinned (only at
    c = -1/3, where loading certificates is allowed): Qhat_c and g_c must equal B36's claimed_Qhat and B20's claimed_g."""
    import time
    from gen43_trackb.mv import g5_claims as GC
    from gen43_trackb.mv.g5_claims import _restricted, _drop_pip, _model
    from gen43_trackb.mv.g5_claims_b3 import _y_coeffs
    from gen43_trackb.mv.gpoly import GPoly, det_cofactor
    from gen43_trackb.mv.mpoly import MPoly
    t0 = time.time()
    out = {}
    cz = _certlike({"zero_blocks": [[0, 4, 4, 12], [8, 12, 0, 8]]})
    v, msg, _ = GC.h_g5_restricted(cz, None)
    out["B07_restricted_zero_blocks"] = [v, msg[:120]]
    v, msg, _ = GC.h_g5_R8(_certlike({}), None)
    out["B08_rank_bound"] = [v, msg[:120]]
    M, _ = _model(cz)
    R = _restricted(M)
    X = [[_drop_pip(e) for e in row] for row in R["At"]]
    D = _drop_pip(R["d0"])
    xd = GPoly.var(4, 0) * D
    mid = det_cofactor([[(xd if i == j else GPoly(4)) - X[i][j] for j in range(4, 8)] for i in range(4, 8)])
    if not mid.im().is_zero():
        out["Qhat"] = "middle-block determinant not real"
        out["seconds"] = round(time.time() - t0, 1)
        return out
    Dr = D.re()
    qh = mid.re().exact_div(Dr * Dr * Dr)
    ok_div = (qh * Dr * Dr * Dr - mid.re()).is_zero()
    out["Qhat_exact_division"] = ok_div
    xdeg = max((e[0] for e in qh.t), default=0)
    out["Qhat_x_degree"] = xdeg
    out["Qhat_even_in_x"] = all(e[0] % 2 == 0 for e in qh.t)
    v, msg, _ = GC.h_g5_dispersion(_certlike({"claimed_Qhat": qh.to_json()}), None)
    out["B09_dispersion"] = [v, msg[:160]]
    a0, a1, a2 = _y_coeffs(qh) if out["Qhat_even_in_x"] and xdeg <= 4 else (None, None, None)
    if a0 is not None:
        t = MPoly(4, {(0, 0, 0, 2): Fraction(1)})
        r = MPoly(4, {(0, 0, 0, 0): Fraction(1)}) + t
        r2 = r * r
        g = a2 * r2 * r2 + a1 * r2 + a0
        out["g_c_terms"] = len(g.t)
        import hashlib, json
        out["Qhat_sha256"] = hashlib.sha256(json.dumps(qh.to_json(), sort_keys=True).encode()).hexdigest()
        out["g_sha256"] = hashlib.sha256(json.dumps(g.to_json(), sort_keys=True).encode()).hexdigest()
        if compare_pinned:
            from . import common as C
            c36 = C.load_cert("G5-B36-offslice-crossing-tau=1_20-eps-approx-1.7454.json")
            c20 = C.load_cert("G5-B20-crossing-poly-and-disc.json")
            out["Qhat_equals_pinned_B36"] = (MPoly.from_json(c36["objects"]["claimed_Qhat"]) - qh).is_zero()
            out["g_equals_pinned_B20"] = (MPoly.from_json(c20["objects"]["claimed_g"]) - g).is_zero()
    same = (out["B07_restricted_zero_blocks"][0] == "CERTIFIED" and out["B08_rank_bound"][0] == "CERTIFIED"
            and out["B09_dispersion"][0] == "CERTIFIED" and ok_div and xdeg == 4 and out["Qhat_even_in_x"])
    out["shape"] = "SAME (block pattern, rank bound, (x^2 - r^2)^4 Qhat with Qhat an even quartic)" if same else "CHANGED"
    out["seconds"] = round(time.time() - t0, 1)
    return out


# ============================================================================ evidence of X(c) and the read-back of c (P-M5)

def x_evidence():
    """X_A of the INSTALLED E1 model (bhmap_defs.Model as installed), in K form, as written to a job's evidence."""
    import bhmap_defs as bd
    Mo = bd.Model(MM, S3 / sp.sqrt(6), 1, sp.Rational(1, 3), sp.Rational(1, 2), q=QS)
    return [[[k_json(to_K(Mo.X[a][i, j])) for j in range(4)] for i in range(4)] for a in range(5)]


def _kel_from_json(d):
    out = {}
    for key, (re, im) in d.items():
        a = int(key.split("^")[1].split()[0])
        b = int(key.split("^")[2])
        out[(a, b)] = (Fraction(re), Fraction(im))
    return out


def readback_c(xev):
    """Read c back from evidence X: X_A(c) - X_A(-1/3) = (i S3/16)(c + 1/3) Gamma_A Fs; solve entrywise, all equal."""
    import bhmap_defs as bd
    Fz = e1_frozen("K")
    Fs = sum((Fz.F[a, b] * bd.G[a] * bd.G[b] for a in range(5) for b in range(5)), bd.Z)
    vals = set()
    for a in range(5):
        GF = bd.eta[a] * bd.G[a] * Fs
        for i in range(4):
            for j in range(4):
                diff = k_add(_kel_from_json(xev[a][i][j]), to_K(Fz.X[a][i, j]), (Fraction(-1), Fraction(0)))
                unit = to_K(sp.I * S3 / 16 * GF[i, j])
                if k_iszero(unit):
                    if not k_iszero(diff):
                        return None, "evidence X differs where Gamma_A Fs vanishes"
                    continue
                # diff = s * unit with s = c + 1/3 rational
                s = None
                for k, u in unit.items():
                    q = gmul(diff.get(k, GZ), ginv(u))
                    if q[1] != 0 or (s is not None and q[0] != s):
                        return None, "not a rational multiple"
                    s = q[0]
                for k in diff:
                    if k not in unit:
                        return None, "extra component"
                vals.add(s)
    if len(vals) != 1:
        return None, f"inconsistent read-back {vals}"
    return vals.pop() - Fraction(1, 3), "ok"


# ============================================================================ checker: compare rows, verify certificate

def _parse_der(dstr):
    # 'Derivative(p12(t, th1, ph1, th2, ph2), th1)'
    inner = dstr[len("Derivative("):-1]
    fn, var = inner.rsplit(", ", 1)
    name = fn.split("(")[0]
    return int(name[1]), int(name[2]), var


def checker_compare_and_verify(rows, chk, points, c, cert):
    """(1) every runner row equals the checker's test-function value at each point (runner rows are num/den with
    monomials in C_i, S_i; den given); groups with no runner row must be 0 in the checker; (2) the certificate y
    re-verified on the checker's own M, b at c: y M = 0 and y b(c) != 0 (rows rebuilt from the checker's values)."""
    import bhmap_defs as bd
    cc = R_(c)
    ok_rows = True
    mism = []
    groups = {}
    for idx, (i, dstr, mon, den, expr) in enumerate(rows):
        r, s, var = _parse_der(dstr)
        groups.setdefault((i, r, s, var), []).append((idx, mon, den, expr))
    for x0 in points:
        sub = dict(zip(bd.COORDS, x0))
        trig = {bd.C1: sp.cos(x0[1]), bd.S1: sp.sin(x0[1]), bd.C2: sp.cos(x0[3]), bd.S2: sp.sin(x0[3])}
        for r in range(5):
            for s in range(4):
                for var in [str(v) for v in bd.COORDS]:
                    vals = chk[(str(x0), r, s, var)]
                    for i in range(4):
                        cv = vals[i].subs(CSYM, cc)
                        g = groups.get((i, r, s, var), [])
                        tot = sp.Integer(0)
                        for idx, mon, den, expr in g:
                            m_ = sp.Integer(1)
                            for sym, e in zip((bd.C1, bd.S1, bd.C2, bd.S2), mon):
                                m_ *= trig[sym] ** e
                            tot += expr.subs(CSYM, cc) * m_ / sp.sympify(den, locals={"S1": bd.S1, "S2": bd.S2, "C1": bd.C1, "C2": bd.C2}).subs(trig)
                        d = sp.expand(sp.radsimp(cv - tot.subs(sp.sqrt(3), S3)))
                        d = sp.expand(d.subs(sp.sqrt(3), S3))
                        if d != 0:
                            d = sp.expand(sp.rem(sp.rem(sp.expand(d), S3 ** 2 - 3, S3), MM ** 2 - R_(M2), MM)) if d.is_polynomial(S3, MM) else d
                        if d != 0:
                            ok_rows = False
                            mism.append((str(x0), i, r, s, var))
    out = {"rows_match_at_points": ok_rows, "mismatches": mism[:5]}
    if cert is not None:
        # rebuild rows from the checker at the first point, scaled by den(x0) (rows are constants in C_i, S_i)
        x0 = points[0]
        trig = {bd.C1: sp.cos(x0[1]), bd.S1: sp.sin(x0[1]), bd.C2: sp.cos(x0[3]), bd.S2: sp.sin(x0[3])}
        ys = [sym for Y in ysyms() for sym in Y]
        yv = {int(k): (Fraction(v[0]), Fraction(v[1])) for k, v in cert["y_nonzero_entries"].items()}
        acc_M = [sp.Integer(0)] * len(ys)
        acc_b = sp.Integer(0)
        for idx, (val) in yv.items():
            i, dstr, mon, den, expr = rows[idx]
            if mon != (0, 0, 0, 0):
                return {**out, "certificate_rechecked": False, "why": "non-constant monomial row in certificate"}
            r, s, var = _parse_der(dstr)
            v = chk[(str(x0), r, s, var)][i].subs(CSYM, cc)
            dn = sp.sympify(den, locals={"S1": bd.S1, "S2": bd.S2, "C1": bd.C1, "C2": bd.C2}).subs(trig)
            row = sp.expand(sp.radsimp(v * dn)).subs(sp.sqrt(3), S3)
            yy = R_(val[0]) + sp.I * R_(val[1])
            lin = [row.coeff(sym) for sym in ys]
            const = sp.expand(row - sum(l * sym for l, sym in zip(lin, ys)))
            acc_M = [a + yy * l for a, l in zip(acc_M, lin)]
            acc_b += yy * (-const)
        yM0 = all(sp.expand(a) == 0 for a in acc_M)
        yb = to_K(sp.expand(acc_b))
        out.update({"certificate_rechecked": bool(yM0 and not k_iszero(yb)), "checker_yM_zero": bool(yM0),
                    "checker_yb": k_json(yb)})
    return out

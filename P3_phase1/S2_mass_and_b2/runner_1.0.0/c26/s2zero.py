"""GEN43 Paper 3, stage S2 (pre-registration v7, GEN43_P3_S2_PREREGISTRATION_2026-12-02_2013.md; owner acceptance
2026-12-02 20:15 CT). Claude-written 2026-12-02.

  - E1-K: the frozen bhmap_defs.Model at the point, built from the raw tuple with m = MM and lam = s/sqrt6 (s, MM
    formal symbols reduced exactly in K = Q(i, sqrt3, m); kfield.py);
  - I1: E1 against E2 (ctx_free / the verifier's model): X, S^rho, d0;
  - I2: the restricted symbol at the fixed 49 x 25 node grid, with the a priori degree bounds;
  - I3: the S3 intertwiner (E1 C26 engine against the verifier chart) at two fixed nodes;
  - R4a / R4b: the divergence-operator system and the divergence identity at the point (S3 method, point-general),
    with the inconsistency certificate and the independent test-function checker, and the R4b witness;
  - R5: read-back of every input from computed objects;
  - the pointwise cross-check (section 4 item 3).
"""
import sys
import time
from fractions import Fraction

import sympy as sp

from . import common as C
from .kfield import KF, KStop, S_SYM, MM_SYM, Q, q_of, kpoly_eval

TH = sp.Symbol("theta")
QS = sp.Symbol("q")
CSYM = sp.Symbol("c")
C0 = Fraction(-1, 3)
PIP = Fraction(1, 2)
MUTANT = None            # S2 planted bugs in E1: "Q-M2" (b1 <-> b2), "Q-M4" (m^2 for m), "Q-M7" (-m)

TAU_NODES = [Fraction(i, 53) for i in range(-12, 13)]
THETA_NODES = [Fraction(j, 7) for j in range(-24, 25)]
THETA_RESERVE = [Fraction(25, 7), Fraction(-25, 7), Fraction(26, 7), Fraction(-26, 7), Fraction(27, 7),
                 Fraction(-27, 7), Fraction(28, 7), Fraction(-28, 7)]
I3_NODES = [(Fraction(1, 53), Fraction(1, 7)), (Fraction(12, 53), Fraction(24, 7))]
BOUND_THETA, BOUND_TAU = 48, 24


def R_(x):
    x = Fraction(x)
    return sp.Rational(x.numerator, x.denominator)


def fs(x):
    return C.fs(x)


# ============================================================================ E1-K at a point

def e1k_model(b2, m2, q=None, c=None):
    """The frozen bhmap_defs.Model at (b1, b2) = (1, b2), m = MM, lam = s/sqrt6, pi' = 1/2. q defaults to
    (mu + theta)/3 with mu = s*MM. If c is given and != -1/3, X and Y are replaced by the c-family (S3 form; used
    only by the planted bug Q-M6 at c = 1/5). MUTANT applies the E1 planted bugs."""
    import bhmap_defs as bd
    m = MM_SYM
    b1v, b2v = sp.Integer(1), R_(b2)
    if MUTANT == "Q-M2":
        b1v, b2v = b2v, b1v
    if MUTANT == "Q-M4":
        m = R_(m2)
    if MUTANT == "Q-M7":
        m = -MM_SYM
    lam = S_SYM / sp.sqrt(6)
    if q is None:
        q = (S_SYM * MM_SYM + TH) / 3
    Mo = bd.Model(m, lam, b1v, b2v, R_(PIP), q=q)
    if c is not None and Fraction(c) != C0:
        G, eta = bd.G, bd.eta
        Fs = sum((Mo.F[a, b] * G[a] * G[b] for a in range(5) for b in range(5)), bd.Z)
        lc = sp.I * S_SYM / 16
        cc = R_(c)
        Mo.X = [-(m / 3) * eta[a] * G[a] + lc * (Fs * eta[a] * G[a] + cc * eta[a] * G[a] * Fs) for a in range(5)]
        Mo.Y = [-(m / 3) * eta[a] * G[a] + lc * (eta[a] * G[a] * Fs + cc * Fs * eta[a] * G[a]) for a in range(5)]
    return Mo


def kth(F, expr):
    """A polynomial in theta with coefficients polynomial in s, MM over Q(i) -> list of K elements (low -> high)."""
    e = sp.expand(expr)
    if e == 0:
        return []
    P = sp.Poly(e, TH)
    cs = P.all_coeffs()[::-1]
    return [F.from_sympy(c) for c in cs]


def kth_trim(F, p):
    p = list(p)
    while p and F.iszero(p[-1]):
        p.pop()
    return p


# ============================================================================ E2 objects at a point

def e2_capture(b2, m2):
    """Construct the FROZEN g5.Model at (1, b2, m2) and capture its local X (sys.settrace; no copy of the code)."""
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
        Mf = G.Model("ray", 1, Fraction(b2), Fraction(m2))
    finally:
        sys.settrace(old)
    return Mf, cap["X"]


def gpoly_base_to_K(F, p):
    """Base-ring GPoly (m, lt, eps, pip, tau) with no eps, pip, tau -> K element (m -> MM, lt -> s)."""
    out = {}
    for e, c in p.t.items():
        if any(e[2:]):
            raise RuntimeError("unexpected eps/pip/tau in X")
        el = F.gauss(c[0], c[1])
        for _ in range(e[0]):
            el = F.mul(el, F.basis(2))
        for _ in range(e[1]):
            el = F.mul(el, F.basis(1))
        out = F.add(out, el)
    return out


# ============================================================================ I1

def i1(b2, m2, w, ctx):
    """E1's X, S^rho and d0 against ctx_free's (E2). Y: E2 has no Y object (deviation log D-S2-1); E1's frozen Y is
    compared with the Yhat derived in R4a instead."""
    t0 = time.time()
    F = KF(m2)
    Mo = e1k_model(b2, m2)
    _, X2 = e2_capture(b2, m2)
    okX = all(F.eq(F.from_sympy(Mo.X[a][i, j]), gpoly_base_to_K(F, X2[a][i][j]))
              for a in range(5) for i in range(4) for j in range(4))
    V = ctx.V
    okS = True
    S1k = []
    for r in range(5):
        rows = []
        for i in range(4):
            row = []
            for j in range(4):
                p1 = kth(F, Mo.S[r][i, j])
                re, im = V["_to_theta"](ctx.M.to_ray(ctx.M.S_base[r][i][j]), w, Fraction(0))
                n = max(len(p1), len(re), len(im))
                for k in range(n):
                    a = p1[k] if k < len(p1) else {}
                    b = F.gauss(re[k] if k < len(re) else 0, im[k] if k < len(im) else 0)
                    if not F.eq(a, b):
                        okS = False
                row.append(p1)
            rows.append(row)
        S1k.append(rows)
    d0e1 = kth(F, Mo.S[0].det(method="berkowitz"))
    d0e1 = kth_trim(F, d0e1)
    d0e2 = ctx.d0_theta(w)
    n = max(len(d0e1), len(d0e2))
    okd0 = all(F.eq(d0e1[k] if k < len(d0e1) else {}, F.gauss(d0e2[k] if k < len(d0e2) else 0)) for k in range(n))
    return {"X_equal": bool(okX), "S_equal": bool(okS), "d0_equal": bool(okd0),
            "Y": "E2 has no Y object; E1's Y is checked against the R4a-derived Yhat (deviation log D-S2-1)",
            "seconds": round(time.time() - t0, 1)}, {"F": F, "Mo": Mo, "S": S1k, "d0": d0e1}


# ============================================================================ I2

def _gq(x):
    a, b = sp.expand(x).as_real_imag()
    if not (a.is_Rational and b.is_Rational):
        raise KStop(f"not a Gaussian rational: {x}")
    return (Fraction(int(a.p), int(a.q)), Fraction(int(b.p), int(b.q)))


def _kmat(F, Mx):
    return [[F.gauss(*_gq(Mx[i, j])) for j in range(Mx.cols)] for i in range(Mx.rows)]


def _mp_degrees_theta_tau(mp):
    """Verifier MPoly (x, mu, eps, tau) at fixed w -> (deg_theta, deg_tau): theta = mu * eps, so deg_theta = eps exponent."""
    dth = max((e[2] for e in mp.t), default=0)
    dta = max((e[3] for e in mp.t), default=0)
    return dth, dta


def i2(b2, m2, w, ctx, e1, log=None, mut=None, nodes_tau=None):
    """Exact node-by-node comparison det(x d0 - T_E1) = d0^11 (x^2 - r^2)^4 Qhat(x) on the fixed grid."""
    import bhmap_defs as bd
    from gen43_trackb.mv.g5_claims import _chart
    t0 = time.time()
    F, Mo, Sk, d0p = e1["F"], e1["Mo"], e1["S"], e1["d0"]
    out = {"bounds": {"theta": BOUND_THETA, "tau": BOUND_TAU}}
    # d0 check first (v7): not identically zero, degree <= 4 in theta
    if not d0p:
        out["stop"] = "d0 is identically zero"
        return out
    out["d0_degree_theta"] = len(d0p) - 1
    if len(d0p) - 1 > 4:
        out["stop"] = f"deg_theta d0 = {len(d0p) - 1} > 4"
        return out
    # RHS degree bounds (from ctx_free's Qhat and d0)
    a0, a1, a2 = ctx.a0, ctx.a1, ctx.a2
    dq = [_mp_degrees_theta_tau(a) for a in (a0, a1, a2)]
    d0deg = len(ctx.d0_theta(w)) - 1
    rhs_th = 11 * d0deg + max(d[0] for d in dq)
    rhs_ta = 16 + max(d[1] for d in dq)              # (x^2 - r^2)^4 has deg_tau <= 16; d0 has no tau
    out["rhs_degree_upper_bounds"] = {"theta": rhs_th, "tau": rhs_ta, "Qhat_coeff_degrees_theta_tau": dq}
    if rhs_th > BOUND_THETA or rhs_ta > BOUND_TAU:
        out["stop"] = "the right-hand side exceeds the a priori degree bounds"
        return out
    # theta nodes with d0 != 0 (replacements from the reserve, in order)
    th_nodes, repl = [], []
    reserve = list(THETA_RESERVE)
    for th in THETA_NODES:
        if F.iszero(kpoly_eval(F, d0p, th)):
            nxt = reserve.pop(0)
            while F.iszero(kpoly_eval(F, d0p, nxt)):
                nxt = reserve.pop(0)
            repl.append([fs(th), fs(nxt)])
            th_nodes.append(nxt)
        else:
            th_nodes.append(th)
    out["theta_replacements"] = repl
    taus = nodes_tau or TAU_NODES
    out["nodes"] = [len(th_nodes), len(taus)]
    # constants (E1, from bhmap_defs; Gamma data exact in Q(i))
    G = bd.G
    g3 = {(i, j, k): _kmat(F, bd.g3(i, j, k)) for i in range(5) for j in range(5) for k in range(5)}
    G0Gi_g30jk = {(i, j, k): _kmat(F, G[0] * G[i] * bd.g3(0, j, k)) for i in range(1, 5) for j in range(1, 5)
                  for k in range(1, 5)}
    MMm = _kmat(F, Mo.MMmat)
    MMinv = F.inverse(MMm)                           # exact, M M^-1 = I checked inside
    pip = F.gauss(PIP)
    V = ctx.V
    v, L2g, _L1, delta, Kc = _chart(ctx.M)
    n_ok = 0
    fails = []
    per_tau = []
    for tau in taus:
        r = 1 + tau * tau
        xi = [2 * tau, Fraction(0), 1 - tau * tau, Fraction(0)]
        L1 = _kmat(F, Mo.Lsym([R_(x) for x in xi]))
        L2 = [[_ev_chart(F, V, ctx, e, w, tau) for e in row] for row in L2g]
        Km = [[_ev_chart(F, V, ctx, e, w, tau) for e in row] for row in Kc]
        dl = (1 - tau * tau) ** 2
        B = F.nullspace(L1)
        chk = {"delta != 0": dl != 0, "rank L (E1) = 4": F.rank(L1) == 4, "rank L (E2) = 4": F.rank(L2) == 4,
               "L K = 0 (E1 L)": all(F.iszero(x) for row in F.mat_mul(L1, Km) for x in row),
               "L K = 0 (E2 L)": all(F.iszero(x) for row in F.mat_mul(L2, Km) for x in row),
               "rank K = 12": F.rank(Km) == 12, "B is 16 x 12": len(B) == 16 and len(B[0]) == 12}
        if chk["B is 16 x 12"]:
            chk["L B = 0"] = all(F.iszero(x) for row in F.mat_mul(L1, B) for x in row)
            chk["rank B = 12"] = F.rank(B) == 12
        if not all(chk.values()):
            fails.append({"tau": fs(tau), "checks": chk})
            per_tau.append({"tau": fs(tau), "checks": chk})
            continue
        if mut == "I2-M":                                   # self-test only: one entry of B perturbed
            B = [list(rw) for rw in B]
            B[0][0] = F.add(B[0][0], F.one())
        # pivot rows of B
        rows = _pivot_rows(F, B)
        BI = [B[i] for i in rows]
        BIinv = F.inverse(BI)
        # Qhat coefficients at (w, tau), theta-polys (E2 side)
        qc = ctx.qcoef_theta(w, tau)
        d0e2 = ctx.d0_theta(w)
        tau_ok = 0
        for th in th_nodes:
            Sv = [[[kpoly_eval(F, Sk[rr][i][j], th) for j in range(4)] for i in range(4)] for rr in range(5)]
            d0 = F.det_cofactor(Sv[0])
            if F.iszero(d0):
                fails.append({"tau": fs(tau), "theta": fs(th), "why": "d0 = 0 at a node"})
                continue
            adj = F.adjugate(Sv[0])
            Bblk = [[{} for _ in range(16)] for _ in range(16)]
            for i in (1, 2, 3, 4):
                for k in (1, 2, 3, 4):
                    adjSk = F.mat_mul(adj, Sv[k])
                    acc = [[{} for _ in range(4)] for _ in range(4)]
                    for j in (1, 2, 3, 4):
                        xj = xi[j - 1]
                        if xj == 0:
                            continue
                        t1 = g3[(i, j, k)]
                        t2 = F.mat_mul(g3[(0, i, j)], adjSk)
                        t3 = G0Gi_g30jk[(i, j, k)]
                        for a in range(4):
                            for b in range(4):
                                e = F.sub(F.mul(t1[a][b], d0), t2[a][b])
                                e = F.add(e, F.mul(F.mul(t3[a][b], d0), pip))
                                acc[a][b] = F.add(acc[a][b], F.scale_q(e, xj))
                    for a in range(4):
                        for b in range(4):
                            Bblk[4 * (i - 1) + a][4 * (k - 1) + b] = acc[a][b]
            P = F.mat_mul(MMinv, Bblk)                      # d0 * P
            PB = F.mat_mul(P, B)
            T = F.mat_mul(BIinv, [PB[i] for i in rows])
            BT = F.mat_mul(B, T)
            if not all(F.eq(PB[i][j], BT[i][j]) for i in range(16) for j in range(12)):
                fails.append({"tau": fs(tau), "theta": fs(th), "why": "d0 P B != B T"})
                continue
            cp = F.charpoly(T)                               # det(y I - T), low -> high
            lhs = []
            dk = F.one()
            for k in range(13):
                lhs.append(F.mul(cp[k], dk))
                dk = F.mul(dk, d0)
            # RHS (E2): d0^11 (x^2 - r^2)^4 (a2 x^4 + a1 x^2 + a0)
            from gen43_trackb.mv import poly as UP
            d0v = UP.ev(d0e2, th)
            av = [UP.ev(qc[kk], th) for kk in range(3)]
            qx = [av[0], 0, av[1], 0, av[2]]
            bx = [r ** 8, 0, -4 * r ** 6, 0, 6 * r ** 4, 0, -4 * r ** 2, 0, 1]     # (x^2 - r^2)^4
            prod = [Fraction(0)] * 13
            for i_, ci in enumerate(bx):
                if ci == 0:
                    continue
                for j_, cj in enumerate(qx):
                    if cj == 0:
                        continue
                    prod[i_ + j_] += ci * cj
            f11 = d0v ** 11
            ok = all(F.eq(lhs[k], F.gauss(f11 * prod[k])) for k in range(13))
            if ok:
                n_ok += 1
                tau_ok += 1
            else:
                fails.append({"tau": fs(tau), "theta": fs(th), "why": "characteristic polynomial differs"})
        per_tau.append({"tau": fs(tau), "nodes_ok": tau_ok})
        if log:
            log(f"    I2 tau = {fs(tau)}: {tau_ok}/{len(th_nodes)} nodes agree")
        if mut == "I2-M":
            break
    out["per_tau"] = per_tau
    out["nodes_agree"] = n_ok
    out["nodes_total"] = len(th_nodes) * len(taus)
    out["failures"] = fails[:10]
    out["n_failures"] = len(fails)
    out["inversions"] = F.n_inversions
    out["pass"] = (not fails) and n_ok == len(th_nodes) * len(taus) and len(th_nodes) == 49 and len(taus) == 25
    out["seconds"] = round(time.time() - t0, 1)
    return out


def _ev_chart(F, V, ctx, e, w, tau):
    re, im = V["_to_theta"](ctx.M.to_ray(e), w, tau)
    if any(re[1:]) or any(im[1:]):
        raise RuntimeError("chart entry depends on theta")
    return F.gauss(re[0] if re else 0, im[0] if im else 0)


def _pivot_rows(F, B):
    """12 rows of B (16 x 12) forming an invertible block: greedy by exact rank."""
    rows = []
    for i in range(len(B)):
        if F.rank([B[k] for k in rows + [i]]) == len(rows) + 1:
            rows.append(i)
        if len(rows) == 12:
            break
    if len(rows) != 12:
        raise KStop("no 12 independent rows in B")
    return rows


# ============================================================================ I3: the S3 intertwiner, point-general

def intertwiner(ctx, w, tau, theta=None, field_p=None, interval=None, mut=None):
    """E1 (C26 engine e1.restricted, at the installed point) against E2 (verifier chart) at (tau, theta), theta a
    rational node or a real root given by its factor field_p (low -> high) and isolating interval. Checks: rank L = 4
    on both sides; L B = L K = 0 with both engines' L; rank B = rank K = 12; B = K S with S from rows 4..15; det S != 0;
    T_E2 S = S T_E1 in the field Q(i)[theta]/(p)."""
    from . import e1 as E1
    from . import linalg as LA
    from .e2 import matrices
    from gen43_trackb.mv.g5_claims import _chart
    tau = Fraction(tau)
    if field_p is None:
        theta = Fraction(theta)
        field_p = [-theta, Fraction(1)]
        interval = [theta, theta]
    pt = {"w": str(w), "tau": str(tau), "p": [str(c) for c in field_p], "interval": [str(x) for x in interval]}
    Fe = E1.e1_field([Fraction(c) for c in field_p])
    T1, checks1, aux = E1.restricted(Fe, E1.ray_xi(tau), w)
    if T1 is None:
        return {"ok": False, "why": "E1 restricted failed", "checks": [(a, bool(b)) for a, b in checks1]}
    G = KF(Fraction(823, 142944))                     # only Gaussian-rational arithmetic is used here (B, K, S, L)
    Bm = [[G.gauss(*_gq(aux["B"][i, j])) for j in range(12)] for i in range(16)]
    L1m = [[G.gauss(*_gq(aux["L"][i, j])) for j in range(16)] for i in range(4)]
    ae, cm, Am, D0 = matrices(ctx, pt)
    V = ctx.V
    v, L2g, _L1, delta, K = _chart(ctx.M)
    Km = [[_ev_chart(G, V, ctx, e, w, tau) for e in row] for row in K]
    L2m = [[_ev_chart(G, V, ctx, e, w, tau) for e in row] for row in L2g]
    o = {"rank L (E1) = 4": G.rank(L1m) == 4, "rank L (E2) = 4": G.rank(L2m) == 4,
         "L B = 0 (E1 L)": all(G.iszero(x) for r in G.mat_mul(L1m, Bm) for x in r),
         "L K = 0 (E2 L)": all(G.iszero(x) for r in G.mat_mul(L2m, Km) for x in r),
         "L B = 0 (E2 L)": all(G.iszero(x) for r in G.mat_mul(L2m, Bm) for x in r),
         "L K = 0 (E1 L)": all(G.iszero(x) for r in G.mat_mul(L1m, Km) for x in r),
         "rank B = 12": G.rank(Bm) == 12, "rank K = 12": G.rank(Km) == 12}
    dval = Km[4][0]
    if not all((G.eq(Km[4 + i][j], dval)) if i == j else G.iszero(Km[4 + i][j]) for i in range(12) for j in range(12)):
        return {"ok": False, "why": "chart rows 4..15 are not delta*I", "o": o}
    di = G.inv(dval)
    S = [[G.mul(Bm[4 + i][j], di) for j in range(12)] for i in range(12)]
    if mut == "I3-M":
        Gs = [[G.one() if i == j else {} for j in range(12)] for i in range(12)]
        Gs[0][1] = G.one()
        Km = G.mat_mul(Km, Gs)
    KS = G.mat_mul(Km, S)
    ii = all(G.eq(KS[i][j], Bm[i][j]) for i in range(16) for j in range(12))
    detS = G.det_cofactor(S) if False else _gdet(G, S)
    # T_E2 S = S T_E1 in Fe
    def kq(x):
        z = x.get(0, (Q(0), Q(0)))
        return Fe.make([Fraction(int(z[0].p), int(z[0].q))], [Fraction(int(z[1].p), int(z[1].q))])
    Sf = [[kq(x) for x in row] for row in S]
    T2f = [[Fe.make(list(e[0]), list(e[1])) for e in row] for row in Am]
    lhs = LA.matmul(Fe, T2f, Sf)
    rhs = LA.matmul(Fe, Sf, T1)
    resid_zero = all(Fe.iszero(Fe.sub(lhs[i][j], rhs[i][j])) for i in range(12) for j in range(12))
    ok = all(o.values()) and ii and not G.iszero(detS) and resid_zero and all(bool(b) for _, b in checks1)
    return {"ok": bool(ok), "point": {"tau": fs(tau), "p": [str(c) for c in field_p], "interval": [str(x) for x in interval]},
            "o": o, "B_eq_KS": ii, "det_S_nonzero": not G.iszero(detS), "residual_zero": resid_zero,
            "E1_checks": [(a, bool(b)) for a, b in checks1]}


def _gdet(F, A):
    """Determinant by exact elimination (pivots non-zero by the zero test)."""
    A = [list(r) for r in A]
    n = len(A)
    d = F.one()
    for col in range(n):
        p = next((i for i in range(col, n) if not F.iszero(A[i][col])), None)
        if p is None:
            return {}
        if p != col:
            A[col], A[p] = A[p], A[col]
            d = F.neg(d)
        d = F.mul(d, A[col][col])
        iv = F.inv(A[col][col])
        for i in range(col + 1, n):
            if not F.iszero(A[i][col]):
                f = F.mul(A[i][col], iv)
                A[i] = [F.sub(x, F.mul(f, y)) for x, y in zip(A[i], A[col])]
    return d


# ============================================================================ R4a: the divergence-operator system

def ysyms():
    return [sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"y{A}_{i}{j}")) for A in range(5)]


def yhat_rows(b2, m2, c=C0):
    """S3 route 1 at the point: (D + Yhat)_A R^A with X = X(c) of the frozen form at (b2, m2), Yhat = 80 unknowns,
    q a free symbol; first-derivative coefficients collected, rewritten on the chart (S_i, C_i), split by monomial."""
    import bhmap_defs as bd
    Mo = e1k_model(b2, m2, q=QS, c=c)
    Mo.Y = ysyms()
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


def split_rows(F, rows):
    ys = [s for Y in ysyms() for s in Y]
    M, B = [], []
    for r in rows:
        e = r[4]
        lin = [e.coeff(s) for s in ys]
        const = sp.expand(e - sum(l * s for l, s in zip(lin, ys)))
        for l in lin:
            if l.free_symbols:
                raise KStop("coefficient of an unknown is not a constant")
        M.append([F.gauss(*_gq(l)) for l in lin])
        B.append(F.from_sympy(-const))
    return M, B


def eliminate(F, M, B):
    """Gauss-Jordan on M (Q(i)) with the same row operations on b (K) and on an identity block E."""
    m, n = len(M), len(M[0])
    A = [list(r) for r in M]
    b = [dict(x) for x in B]
    E = [[F.one() if i == j else {} for j in range(m)] for i in range(m)]
    piv = []
    r = 0
    for col in range(n):
        p = next((i for i in range(r, m) if not F.iszero(A[i][col])), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        b[r], b[p] = b[p], b[r]
        E[r], E[p] = E[p], E[r]
        iv = F.inv(A[r][col])
        piv.append(col)
        A[r] = [F.mul(x, iv) for x in A[r]]
        E[r] = [F.mul(x, iv) for x in E[r]]
        b[r] = F.mul(b[r], iv)
        for i in range(m):
            if i != r and not F.iszero(A[i][col]):
                f = A[i][col]
                A[i] = [F.sub(x, F.mul(f, y)) for x, y in zip(A[i], A[r])]
                E[i] = [F.sub(x, F.mul(f, y)) for x, y in zip(E[i], E[r])]
                b[i] = F.sub(b[i], F.mul(f, b[r]))
        r += 1
    return {"rank": r, "pivots": piv, "residuals": [(k, b[k]) for k in range(r, m)], "E": E,
            "sol": {piv[i]: b[i] for i in range(r)}, "n": n}


def certificate(F, el, M, B):
    for k, val in el["residuals"]:
        if F.iszero(val):
            continue
        y = el["E"][k]
        yM_zero = all(F.iszero(F._dot([y[i] for i in range(len(M))], [M[i][j] for i in range(len(M))]))
                      for j in range(len(M[0])))
        yb = {}
        for i in range(len(M)):
            if y[i]:
                yb = F.add(yb, F.mul(y[i], B[i]))
        return {"row": k, "y": {str(i): F.to_json(y[i]) for i in range(len(y)) if y[i]},
                "yM_zero": bool(yM_zero), "yb": F.to_json(yb), "yb_nonzero": not F.iszero(yb)}
    return None


def r4a(b2, m2, c=C0):
    F = KF(m2)
    t0 = time.time()
    rows, second, q_in = yhat_rows(b2, m2, c)
    M, B = split_rows(F, rows)
    el = eliminate(F, M, B)
    solvable = all(F.iszero(v) for _, v in el["residuals"])
    out = {"equations": len(rows), "unknowns": 80, "rank": el["rank"], "solvable": solvable,
           "second_derivatives_left": second, "q_appears": q_in}
    if solvable:
        out["dimension"] = 80 - el["rank"]
        if out["dimension"] == 0:
            vals = []
            for col in range(80):
                kel = el["sol"][col]
                vals.append(sum(((R_(Fraction(int(v[0].p), int(v[0].q))) + sp.I * R_(Fraction(int(v[1].p), int(v[1].q))))
                                 * [1, S_SYM, MM_SYM, S_SYM * MM_SYM][k] for k, v in kel.items()), sp.Integer(0)))
            Yd = [sp.Matrix(4, 4, vals[16 * A:16 * A + 16]) for A in range(5)]
            Mf = e1k_model(b2, m2, q=QS, c=c)
            out["equals_frozen_Y"] = all(F.eq(F.from_sympy(Yd[A][i, j]), F.from_sympy(Mf.Y[A][i, j]))
                                         for A in range(5) for i in range(4) for j in range(4))
            out["_Y"] = Yd
    else:
        cert = certificate(F, el, M, B)
        out["certificate"] = cert
        out["_rows"] = rows
    out["seconds"] = round(time.time() - t0, 1)
    return out


# ---------------------------------------------------------------- the independent test-function checker (R4a)

def checker_rows(b2, m2, c=C0, points=None):
    """Independent rebuild of the first-derivative coefficients by TEST FUNCTIONS (S3 audit A-S3-1 method): the frozen
    model with its X overwritten by the checker's OWN X(c) built here from the inputs, Y by the 80 unknowns. For
    psi = (x_k - x0_k) in one component, (D + Yhat)_A R^A at x0 is exactly the coefficient of d_k p_rs at x0."""
    import bhmap_defs as bd
    Mo = bd.Model(MM_SYM, S_SYM / sp.sqrt(6), 1, R_(b2), R_(PIP), q=QS)
    G, eta = bd.G, bd.eta
    Fs = sp.zeros(4, 4)
    for (a, b), v in {(1, 2): 1, (2, 1): -1, (3, 4): R_(b2), (4, 3): -R_(b2)}.items():
        Fs += v * G[a] * G[b]
    lc = sp.I * S_SYM / 16
    cc = R_(c)
    Mo.X = [-(MM_SYM / 3) * eta[a] * G[a] + lc * (Fs * eta[a] * G[a] + cc * eta[a] * G[a] * Fs) for a in range(5)]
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
                    out[(str(x0), r, s, str(xk))] = [sp.expand(sp.radsimp(e.subs(sub))).subs(sp.sqrt(3), S_SYM) for e in v]
    return out, points


def _parse_der(dstr):
    inner = dstr[len("Derivative("):-1]
    fn, var = inner.rsplit(", ", 1)
    name = fn.split("(")[0]
    return int(name[1]), int(name[2]), var


def checker_verify(F, b2, m2, rows, cert, c=C0, mutate=False):
    """Re-verify the certificate y on the checker's own rows at the first chart point: y M = 0 and y b != 0.
    mutate (planted bug Q-M6): one entry of y is altered before re-verification."""
    import bhmap_defs as bd
    chk, points = checker_rows(b2, m2, c)
    x0 = points[0]
    trig = {bd.C1: sp.cos(x0[1]), bd.S1: sp.sin(x0[1]), bd.C2: sp.cos(x0[3]), bd.S2: sp.sin(x0[3])}
    ys = [sym for Y in ysyms() for sym in Y]
    yv = {}
    for k, v in cert["y"].items():
        re_, im_ = Fraction(v.get("1", ["0", "0"])[0]), Fraction(v.get("1", ["0", "0"])[1])
        yv[int(k)] = R_(re_) + sp.I * R_(im_)
    if mutate:
        k0 = sorted(yv)[0]
        yv[k0] = yv[k0] + 1
    acc_M = [sp.Integer(0)] * len(ys)
    acc_b = sp.Integer(0)
    for idx, yy in yv.items():
        i, dstr, mon, den, expr = rows[idx]
        if mon != (0, 0, 0, 0):
            return {"certificate_rechecked": False, "why": "non-constant monomial row in certificate"}
        r, s, var = _parse_der(dstr)
        v = chk[(str(x0), r, s, var)][i]
        dn = sp.sympify(den, locals={"S1": bd.S1, "S2": bd.S2, "C1": bd.C1, "C2": bd.C2}).subs(trig)
        row = sp.expand(sp.radsimp(v * dn)).subs(sp.sqrt(3), S_SYM)
        lin = [row.coeff(sym) for sym in ys]
        const = sp.expand(row - sum(l * sym for l, sym in zip(lin, ys)))
        acc_M = [a + yy * l for a, l in zip(acc_M, lin)]
        acc_b += yy * (-const)
    yM0 = all(sp.expand(a) == 0 for a in acc_M)
    yb = F.from_sympy(sp.expand(acc_b))
    return {"certificate_rechecked": bool(yM0 and not F.iszero(yb)), "checker_yM_zero": bool(yM0),
            "checker_yb": F.to_json(yb), "points": [str(p) for p in points]}


# ============================================================================ R4b: the divergence identity

def r4b(b2, m2, Y=None, inject_bare_false=False):
    """(D + Y)_A R^A - S^rho psi_rho vanishes on the chart (bhmap_defs.vanishes_on_chart), frozen Y at the point.
    If an entry does not vanish, an exact witness is extracted: a non-zero coefficient of the reduced residual, then
    re-computed independently by a test function. inject_bare_false (planted bug Q-M8): the zero test is replaced by a
    bare False with no residual."""
    import bhmap_defs as bd
    t0 = time.time()
    Mo = e1k_model(b2, m2, q=QS)
    if Y is not None:
        Mo.Y = Y
    psi = bd.generic_psi()
    lhs = Mo.div(Mo.R(psi))
    rhs = sum((Mo.S[r] * psi[r] for r in range(5)), sp.zeros(4, 1))
    res = []
    witness = None
    for i, (a, b) in enumerate(zip(lhs, rhs)):
        if inject_bare_false:
            res.append(False)
            continue
        e = sp.expand(sp.expand(a - b).subs(sp.sqrt(3), S_SYM))
        ok = bd.vanishes_on_chart(e)
        res.append(bool(ok))
        if not ok and witness is None:
            witness = r4b_witness(m2, e, i)
    out = {"entries_vanish": res, "holds": all(res), "seconds": round(time.time() - t0, 1)}
    if witness is not None:
        out["witness"] = witness
    return out


def r4b_witness(m2, e, i):
    """A specific non-zero coefficient of the reduced residual: (atom, monomial in C1, S1, C2, S2) with a K value."""
    import bhmap_defs as bd
    F = KF(m2)
    ex = sp.expand(bd.to_poly_trig(e))
    num, den = sp.fraction(sp.together(ex))
    num = sp.expand(num)
    num = sp.rem(sp.rem(num, bd.C1 ** 2 + bd.S1 ** 2 - 1, bd.C1), bd.C2 ** 2 + bd.S2 ** 2 - 1, bd.C2)
    atoms = sorted(num.atoms(sp.Derivative) | {f for f in num.atoms(sp.Function) if not isinstance(f, sp.Derivative)
                                               and f.func.__name__.startswith("p")}, key=str)
    for at in atoms:
        co = sp.expand(num).coeff(at)
        if co == 0:
            continue
        P = sp.Poly(co, bd.C1, bd.S1, bd.C2, bd.S2)
        for mon, cf in P.terms():
            try:
                val = F.from_sympy(cf)
            except KStop:
                continue
            if not F.iszero(val):
                return {"entry": i, "atom": str(at), "monomial_C1_S1_C2_S2": list(mon), "denominator": str(den),
                        "value": F.to_json(val)}
    return {"entry": i, "atom": None, "why": "no decidable non-zero coefficient found"}


def classify_r4(at_paper, a, b):
    """Pre-specified handling (v7, section 2.2 R4). Returns (status, reason); status in
    STOP / NOT APPLICABLE / ERROR / PASS."""
    if a.get("second_derivatives_left") or a.get("q_appears"):
        return "STOP", "R4a system malformed (second derivatives or q present)"
    if a["solvable"]:
        if a["dimension"] > 0:
            return "STOP", "R4a has more than one solution (non-trivial null space)"
        if not a.get("equals_frozen_Y"):
            return "STOP", "R4a unique solution differs from the frozen Y"
        if b is None:
            return "ERROR", "R4b not run"
        if b["holds"]:
            return "PASS", "R4a unique = frozen Y; R4b holds"
        if at_paper:
            return "STOP", "R4b fails at the paper's point"
        w = b.get("witness")
        if not w or not w.get("atom") or not w.get("checker_nonzero"):
            return "ERROR", "R4b false without an exact, independently re-verified witness"
        return "NOT APPLICABLE", "R4b: the divergence identity fails (exact witness, re-verified)"
    if at_paper:
        return "STOP", "R4a has no solution at the paper's point"
    cert = a.get("certificate") or {}
    if cert.get("yM_zero") and cert.get("yb_nonzero") and (a.get("checker") or {}).get("certificate_rechecked"):
        return "NOT APPLICABLE", "R4a: no divergence operator of the frozen form (certificate re-verified)"
    return "ERROR", "R4a no-solution case without a re-verified certificate"


def r4b_witness_check(b2, m2, witness, Y=None):
    """Independent re-computation of the witness atom's coefficient by a test function (psi linear in one component,
    vanishing at x0, for a first-derivative atom; psi constant for a zeroth-order atom) at two symbolic chart points;
    re-verified if it is non-zero at either (the same Y as the R4b check)."""
    import bhmap_defs as bd
    if not witness or not witness.get("atom"):
        return False
    at = witness["atom"]
    F = KF(m2)
    Mo = e1k_model(b2, m2, q=QS)
    if Y is not None:
        Mo.Y = Y
    for x0 in [(0, sp.pi / 2, 0, sp.pi / 2, 0), (0, sp.pi / 3, sp.Rational(1, 5), 2 * sp.pi / 3, 0)]:
        sub = dict(zip(bd.COORDS, x0))
        psi = [sp.zeros(4, 1) for _ in range(5)]
        if at.startswith("Derivative("):
            r, s, var = _parse_der(at)
            k = [str(v) for v in bd.COORDS].index(var)
            psi[r][s] = bd.COORDS[k] - x0[k]
        else:
            r, s = int(at[1]), int(at[2])
            psi[r][s] = sp.Integer(1)
        lhs = Mo.div(Mo.R(psi))
        rhs = sum((Mo.S[rr] * psi[rr] for rr in range(5)), sp.zeros(4, 1))
        v = sp.expand(sp.radsimp((lhs[witness["entry"]] - rhs[witness["entry"]]).subs(sub)))
        v = sp.expand(v.subs(sp.sqrt(3), S_SYM))
        try:
            if not F.iszero(F.from_sympy(v)):
                return True
        except KStop:
            continue
    return False


# ============================================================================ R5: read-back

def readback_e1(b2, m2):
    """From E1's computed objects: m with its sign from the mass term of X; b1, b2 (signed) from the theta-term of S^3
    and S^1 ((i/6) F_ab Gamma^{ab rho}); c and lam c1 from the Pauli term of X (lam c1 = k s, k read); lam^2 =
    (lam c1)^2 / c1^2 and the sign of (lam c1) / c1; pi' from P(xi) at a fixed xi (P is affine in pi')."""
    import bhmap_defs as bd
    F = KF(m2)
    Mo = e1k_model(b2, m2)
    G, eta = bd.G, bd.eta
    out = {}

    def gdiv(x, y):
        den = y[0] ** 2 + y[1] ** 2
        return ((x[0] * y[0] + x[1] * y[1]) / den, (x[1] * y[0] - x[0] * y[1]) / den)

    def fr(z):
        return (Fraction(int(z[0].p), int(z[0].q)), Fraction(int(z[1].p), int(z[1].q)))
    ks, stray = set(), False
    Xk = [[[F.from_sympy(Mo.X[a][i, j]) for j in range(4)] for i in range(4)] for a in range(5)]
    for a in range(5):
        Gl = eta[a] * G[a]
        for i in range(4):
            for j in range(4):
                el = Xk[a][i][j]
                if 0 in el or 3 in el:
                    stray = True
                if Gl[i, j] != 0:
                    k = gdiv(fr(el.get(2, (Q(0), Q(0)))), _gq(Gl[i, j]))
                    ks.add(k)
    out["mass_coefficient_of_m"] = sorted(str(k[0]) if k[1] == 0 else f"{k[0]}+{k[1]}i" for k in ks)
    out["stray_components_in_X"] = stray
    out["m_sign"] = "+" if (len(ks) == 1 and next(iter(ks)) == (Fraction(-1, 3), 0) and not stray) else "?"
    # b1, b2 from the theta-coefficient of S^3 and S^1: (i/6) * 2 b1 Gamma^{123}, (i/6) * 2 b2 Gamma^{341}
    def theta_coef_ratio(r, gm):
        vals = set()
        for i in range(4):
            for j in range(4):
                if gm[i, j] != 0:
                    p = kth(F, Mo.S[r][i, j])
                    c1_ = p[1] if len(p) > 1 else {}
                    if any(k != 0 for k in c1_):
                        vals.add("non-Gaussian")
                        continue
                    vals.add(gdiv(fr(c1_.get(0, (Q(0), Q(0)))), _gq(gm[i, j])))
        return vals
    v3 = theta_coef_ratio(3, bd.g3(1, 2, 3))
    v1 = theta_coef_ratio(1, bd.g3(3, 4, 1))
    try:
        (r3,), (r1,) = v3, v1
        b1r, b2r = r3[1] * 3, r1[1] * 3            # (i/6) * 2 b = i b/3
        out["b1"], out["b2"] = str(b1r), str(b2r)
    except (ValueError, TypeError):
        out["b1"] = out["b2"] = f"not determined ({v3}, {v1})"
        return out
    # Pauli term: s-component of X_A = k (Fs Gamma_A + c Gamma_A Fs), Fs = 2 b1 G1 G2 + 2 b2 G3 G4 (b read above)
    ksym, csym = sp.symbols("KK CC")
    Fs = 2 * R_(b1r) * G[1] * G[2] + 2 * R_(b2r) * G[3] * G[4]
    eqs = []
    for a in range(5):
        Gl = eta[a] * G[a]
        Wn = Fs * Gl
        Wc = Gl * Fs
        for i in range(4):
            for j in range(4):
                pa = fr(Xk[a][i][j].get(1, (Q(0), Q(0))))
                val = R_(pa[0]) + sp.I * R_(pa[1])
                eqs.append(sp.expand(val - ksym * (Wn[i, j] + csym * Wc[i, j])))
    sol = sp.solve([e for e in eqs if e != 0], [ksym, csym], dict=True)
    if len(sol) != 1:
        out["c"] = f"not uniquely determined ({len(sol)} solutions)"
        return out
    kk, cc = sol[0][ksym], sol[0][csym]
    out["c"] = str(cc)
    out["lam_c1"] = f"({kk}) * sqrt3"
    lc = F.from_sympy(kk * S_SYM)
    lam2 = F.div(F.mul(lc, lc), F.gauss(Fraction(-3, 128)))           # c1^2 = -3/128
    out["lam2"] = F.to_json(lam2)
    out["lam2_is_1/2"] = F.eq(lam2, F.gauss(Fraction(1, 2)))
    # (lam c1) / c1 = k s / (i sqrt6 / 16) = (16 k / i) (s / sqrt6): sign of the real number 16 k / i
    r_ = sp.expand(16 * kk / sp.I)
    out["lam_sign"] = "+" if (r_.is_real and r_ > 0) else "-"
    # pi' from P: P(xi) is affine in pi'; solve P_num = P(pi'_sym) entrywise
    xi = [sp.Rational(1, 3), 0, sp.Rational(8, 9), 0]
    pp = sp.Symbol("PP")
    Mq = bd.Model(sp.Integer(1), sp.Integer(1), 1, R_(b2), pp, q=sp.Integer(1))
    D = (Mq.Psym(xi) - Mo.__class__(sp.Integer(1), sp.Integer(1), 1, R_(b2), Mo.pip, q=sp.Integer(1)).Psym(xi))
    sols = {str(s_) for e in D.applyfunc(sp.expand) if e != 0 for s_ in sp.solve(e, pp)}
    out["pip"] = sorted(sols)
    return out


def readback_point(ctx, w):
    """From the COMPUTING context's E2 objects (the job's ctx): b1, b2 from S^rho (the Einstein constant part gives
    b_i^2, the q-term gives the signs); m^2 from S^0 (ray constant part against the base-ring m^2 coefficient); w from
    g (run separately by readback_w); lam^2 = w / (6 m^2); the q slope from the eps-term."""
    from gen43_trackb.mv import g5 as G
    M = ctx.M
    out = {}
    S = M.S_base

    def coef(p, exp):
        return p.t.get(exp, (Fraction(0), Fraction(0)))
    # base exponents (m, lt, eps, pip, tau)
    g0 = G._cs(G.GAMMA[0], G._c(1))
    # S^0 constant part = Ein0/2 Gamma_0 + ... (m^2 and lt^2 terms are separate monomials in the base ring)
    c00 = [[coef(S[0][i][j], (0, 0, 0, 0, 0)) for j in range(4)] for i in range(4)]
    c11 = [[coef(S[1][i][j], (0, 0, 0, 0, 0)) for j in range(4)] for i in range(4)]
    c33 = [[coef(S[3][i][j], (0, 0, 0, 0, 0)) for j in range(4)] for i in range(4)]

    def ratio(A, Gm):
        vals = set()
        for i in range(4):
            for j in range(4):
                gv = Gm[i][j]
                if gv != (Fraction(0), Fraction(0)) and gv != (0, 0):
                    den = gv[0] ** 2 + gv[1] ** 2
                    vals.add(((A[i][j][0] * gv[0] + A[i][j][1] * gv[1]) / den,
                              (A[i][j][1] * gv[0] - A[i][j][0] * gv[1]) / den))
        return vals
    e0 = ratio(c00, G.GAMMA[0])
    e1_ = ratio(c11, G.GAMMA[1])
    e3 = ratio(c33, G.GAMMA[3])
    # Ein = [-(b1^2 + b2^2), -b2^2, -b2^2, -b1^2, -b1^2]; S^r const = Ein_r / 2 Gamma_r
    try:
        b2sq = -2 * next(iter(e1_))[0]
        b1sq = -2 * next(iter(e3))[0]
        sumsq = -2 * next(iter(e0))[0]
        out["b1^2"], out["b2^2"] = str(b1sq), str(b2sq)
        out["Ein_consistent"] = (len(e0) == len(e1_) == len(e3) == 1 and sumsq == b1sq + b2sq)
    except StopIteration:
        out["Ein_consistent"] = False
        return out
    # signs and q slope from the eps term: coefficient of m*lt*eps in S^3 is (i k_q / 2) * F_12 * 2 Gamma^{123}
    g123 = G.g3c(1, 2, 3)
    g341 = G.g3c(3, 4, 1)
    ce3 = [[coef(S[3][i][j], (1, 1, 1, 0, 0)) for j in range(4)] for i in range(4)]
    ce1 = [[coef(S[1][i][j], (1, 1, 1, 0, 0)) for j in range(4)] for i in range(4)]
    r3 = ratio(ce3, g123)      # = i k_q b1 (F_12 G^{12 3} + F_21 G^{21 3} = 2 b1 G^{123}); i/2 * k_q * 2 b1
    r1 = ratio(ce1, g341)
    try:
        v3 = next(iter(r3))
        v1 = next(iter(r1))
        # v = i * k_q * b  -> imaginary part k_q * b
        kb1, kb2 = v3[1], v1[1]
        from math import isqrt
        b1 = _sqrt_frac(b1sq) * (1 if kb1 > 0 else -1)
        b2 = _sqrt_frac(b2sq) * (1 if kb2 > 0 else -1)
        out["b1"], out["b2"] = str(b1), str(b2)
        out["q_slope"] = str(kb1 / b1) if b1 else None
        out["q_slope_consistent"] = (kb1 / b1 == kb2 / b2) if (b1 and b2) else False
    except (StopIteration, ValueError) as ex:
        out["b_sign_error"] = str(ex)
    # m^2: ray constant part of S^1 = Ein1/2 Gamma_1 + m2 * (base m^2 coefficient)
    Sr1 = [[M.to_ray(S[1][i][j]) for j in range(4)] for i in range(4)]
    cm2 = [[coef(S[1][i][j], (2, 0, 0, 0, 0)) for j in range(4)] for i in range(4)]
    cr = [[Sr1[i][j].t.get((0, 0, 0, 0), (Fraction(0), Fraction(0))) for j in range(4)] for i in range(4)]
    vals = set()
    for i in range(4):
        for j in range(4):
            a = cm2[i][j]
            if a != (Fraction(0), Fraction(0)) and a != (0, 0):
                d = (cr[i][j][0] - c11[i][j][0], cr[i][j][1] - c11[i][j][1])
                den = a[0] ** 2 + a[1] ** 2
                vals.add(((d[0] * a[0] + d[1] * a[1]) / den, (d[1] * a[0] - d[0] * a[1]) / den))
    if len(vals) == 1 and next(iter(vals))[1] == 0:
        m2r = next(iter(vals))[0]
        out["m2"] = str(m2r)
        out["lam2"] = str(Fraction(w) / (6 * m2r))
    else:
        out["m2"] = f"not determined ({len(vals)} values)"
    out["mu_branch"] = "lam=+sqrt(lam2) > 0 <=> mu > 0 (ray mode of the verifier model)"
    return out


def _sqrt_frac(x):
    from math import isqrt
    x = Fraction(x)
    n, d = isqrt(x.numerator), isqrt(x.denominator)
    if n * n != x.numerator or d * d != x.denominator:
        raise ValueError(f"{x} is not a rational square")
    return Fraction(n, d)


def readback_matches(rb, point, w):
    b2, m2 = point
    try:
        return (rb.get("Ein_consistent") is True and Fraction(rb["b1"]) == 1 and Fraction(rb["b2"]) == Fraction(b2)
                and Fraction(rb["m2"]) == Fraction(m2) and Fraction(rb["lam2"]) == Fraction(w) / (6 * Fraction(m2))
                and Fraction(rb["q_slope"]) == Fraction(1, 3) and rb.get("q_slope_consistent") is True)
    except (KeyError, ValueError, TypeError, ZeroDivisionError):
        return False


def readback_e1_matches(rb, point):
    b2, m2 = point
    try:
        return (rb["mass_coefficient_of_m"] == ["-1/3"] and rb["m_sign"] == "+" and Fraction(rb["b1"]) == 1
                and Fraction(rb["b2"]) == Fraction(b2) and Fraction(rb["c"]) == C0 and rb["lam2_is_1/2"]
                and rb["lam_sign"] == "+" and rb["pip"] == ["1/2"])
    except (KeyError, ValueError, TypeError):
        return False

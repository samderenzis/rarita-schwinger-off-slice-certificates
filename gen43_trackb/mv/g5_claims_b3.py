"""M-V handlers added in Stage B revision B3 (Perplexity plan P0-P2, owner-authorized 2026-11-26 20:08 CT).

Exact arithmetic only. Every G-5 object is rebuilt by M-V (mv/g5.py). Tags in reasons: these handlers
certify exact identities / exact pointwise computations; interpretations are left to the report.
"""
from fractions import Fraction
from itertools import combinations

from .. import canon
from . import g5 as G
from .g5_claims import (G5Error, REQ_ZERO, _CACHE, _F, _check_dependence, _drop_pip, _eqmat, _g, _ident, _model,
                        _model_t, _mp, _product, _restricted, _vars_of, _zero_blocks)
from .gpoly import (F0, GPoly, const_mul, const_rank, det_cofactor, gmul, gpoly_eval, madd, mconst, mis_zero, mmul,
                    mscale, mzero)
from .mpoly import MPoly


# ---------------- shared helpers ----------------
def _checked_qhat(c, M):
    """Verify the claimed Qhat against M-V's own middle block (cached) and return it with d0 in (x, mu, eps, tau)."""
    R = _restricted(M)
    key = ("mid", id(M))
    if key not in _CACHE:
        X = [[_drop_pip(e) for e in row] for row in R["At"]]
        D = _drop_pip(R["d0"])
        xd = GPoly.var(4, 0) * D
        mid = det_cofactor([[(xd if i == j else GPoly(4)) - X[i][j] for j in range(4, 8)] for i in range(4, 8)])
        _CACHE[key] = (mid, D)
    mid, D = _CACHE[key]
    qh = MPoly.from_json(c["objects"]["claimed_Qhat"])
    if qh.n != 4:
        raise G5Error("ERROR", "claimed_Qhat must be in (x, mu, eps, tau)")
    if not (mid - D * D * D * _g(qh)).is_zero():
        raise G5Error("REFUTED", "claimed Qhat does not satisfy det(x d0 - d0A_11) = d0^3 Qhat")
    return qh, D.re()


def _y_coeffs(qh):
    """Qhat (even in x) -> [a0, a1, a2] as MPolys in (x, mu, eps, tau) with x-exponent 0."""
    out = [MPoly(4), MPoly(4), MPoly(4)]
    for e, cc in qh.t.items():
        if e[0] % 2 or e[0] > 4:
            raise G5Error("REFUTED", "Qhat is not an even quartic in x")
        k = e[0] // 2
        out[k] = out[k] + MPoly(4, {(0,) + e[1:]: cc})
    return out


def _flip(p, idx):
    return MPoly(p.n, {e: (-cc if sum(e[i] for i in idx) % 2 else cc) for e, cc in p.t.items()})


def _gflip(p, idx):
    return GPoly(p.n, {e: ((-cc[0], -cc[1]) if sum(e[i] for i in idx) % 2 else cc) for e, cc in p.t.items()})


# ---------------- R1 parity ----------------
def h_g5_parity(c, rep):
    """R1. (a) d0 is even in mu alone and in eps alone; (b) d0*P (the full 16x16 numerator M^-1 (d0 P)) and d0*A
    are entrywise invariant under (mu, eps) -> (-mu, -eps), so the intertwiner is the identity; (c) an exact
    witness that d0*A is NOT even in mu alone: entry (i, j) at a rational point differs under mu -> -mu."""
    M, names = _model(c)
    R = _restricted(M)
    d0 = R["d0"].re()
    if not (d0 - _flip(d0, [0])).is_zero() or not (d0 - _flip(d0, [1])).is_zero():
        return "REFUTED", "d0 is not even in mu alone and in eps alone", {}
    P = M.mat_to_ray(mmul(mconst(M.n, M.MMinv), R["B"]))
    if not all((e - _gflip(e, [0, 1])).is_zero() for row in P for e in row):
        return "REFUTED", "d0 P is not invariant under (mu, eps) -> (-mu, -eps)", {}
    At = R["At"]
    if not all((e - _gflip(e, [0, 1])).is_zero() for row in At for e in row):
        return "REFUTED", "d0 A is not invariant under (mu, eps) -> (-mu, -eps)", {}
    o = c["objects"]
    i, j = o["witness_entry"]
    pt = [_F(z) for z in o["witness_point"]]          # (mu, eps, tau); pip absent from A
    e = At[i][j]
    v1 = gpoly_eval(e, [pt[0], pt[1], None, pt[2]])
    v2 = gpoly_eval(e, [-pt[0], pt[1], None, pt[2]])
    if v1 == v2:
        return "REFUTED", "the claimed witness entry does not change under mu -> -mu", {}
    return "CERTIFIED", ("d0 even in mu and in eps separately; d0 P and d0 A invariant under (mu, eps) -> (-mu, -eps) "
                         "(intertwiner = identity); d0 A changes under mu -> -mu alone at the witness entry/point, so "
                         "A (and hence P) is not even in lam at fixed eps"), \
        {"witness_values": [[canon.frac_to_str(v1[0]), canon.frac_to_str(v1[1])], [canon.frac_to_str(v2[0]), canon.frac_to_str(v2[1])]]}


# ---------------- R2 zero blocks ----------------
def h_g5_zero_blocks(c, rep):
    """R2 / B07z: the zero-block pattern of d0 A (chart 1) as its own claim."""
    M, names = _model(c)
    R = _restricted(M)
    ok, blk = _zero_blocks(R["At"], c["objects"].get("zero_blocks"))
    if not ok:
        return "REFUTED", f"claimed zero block {blk} has a nonzero entry", {}
    if c["objects"]["zero_blocks"] != REQ_ZERO:
        raise G5Error("ERROR", "B07z must claim exactly the pattern R8 and the dispersion identity use")
    return "CERTIFIED", "rows 0..3 of d0A are supported in columns 0..3 and rows 8..11 in columns 8..11", {}


# ---------------- R3 multiplicity at the slice crossing ----------------
def h_g5_slice_multiplicity(c, rep):
    """R3: at eps = 0, tau = tau0, mu^2 = w: Qhat = d0 (x^2 - r^2)^2 exactly, so (with B09)
    d0 det(x - A) = d0 (x^2 - r^2)^6: algebraic multiplicity 4 + 2 = 6 at +r and at -r."""
    M, names = _model(c)
    o = c["objects"]
    qh, d0 = _checked_qhat(c, M)
    w, t0, e0 = _F(o["witness_mu2"]), _F(o["slice_tau"]), _F(o["slice_eps"])
    if e0 != 0:
        raise G5Error("ERROR", "slice_eps must be 0 (only then is the point rational in mu^2)")

    def spec(p):
        out = {}
        for e, cc in p.t.items():
            if e[1] % 2:
                if e[2] == 0:
                    raise G5Error("ERROR", "odd mu power at eps = 0")
                continue
            if e[2]:
                continue                                   # eps = 0
            f = cc * w ** (e[1] // 2) * t0 ** e[3]
            out[e[0]] = out.get(e[0], Fraction(0)) + f
        return {k: v for k, v in out.items() if v}
    r0 = 1 + t0 * t0
    q = spec(qh)
    d = spec(d0).get(0, Fraction(0))
    want = {4: d, 2: -2 * d * r0 * r0, 0: d * r0 ** 4}
    want = {k: v for k, v in want.items() if v}
    if q != want:
        return "REFUTED", "Qhat at the slice point is not d0 (x^2 - r^2)^2", {}
    return "CERTIFIED", ("at the slice crossing Qhat = d0 (x^2 - r^2)^2 exactly; with the dispersion identity, "
                         "algebraic multiplicity = 4 (light factor) + 2 (Qhat) = 6 at +r and at -r"), \
        {"r": canon.frac_to_str(r0)}


# ---------------- R4 endpoint tau = 1 in chart 2 ----------------
def h_g5_endpoint_chart2(c, rep):
    """R4: at tau = 1 (xi' = (2, 0, 0, 0), r = 2) in chart 2 (valid there): with A2 = Ahat2/(delta2 d0), delta2 = 4,
    d0 A2 has zero blocks (rows 4..7 in cols 4..7, rows 8..11 in cols 8..11); its 4x4 blocks D1 = rows/cols 4..7 and
    D2 = 8..11 satisfy rank(D - r d0) <= 2 and det(x d0 - D) = d0^4 (x^2 - 4)^2; and det(x d0 - X) = d0^3 Qhat(x, tau=1)
    for the chart-1 Qhat (X = rows/cols 0..3). Hence at tau = 1: rank(A2 - r) <= 4 + 2 + 2 = 8 and
    d0 det(x - A2) = (x^2 - 4)^4 Qhat(x, tau = 1). Replaces the B2 continuity argument."""
    M, names = _model(c)
    qh, _d = _checked_qhat(c, M)
    v = M.covector()
    L = M.L(v)
    n = M.n
    K, Lk, LkLk, delta, rest = G.chart(L, 1, n)
    N = mmul(mconst(n, M.MMinv), mmul(M.Bnum(v), K))
    Ah = [M.mat_to_ray([N[r]])[0] for r in rest]            # rows in (mu, eps, pip, tau)
    one = Fraction(1)

    def at1(p):                                             # tau = 1, divide by delta2 = 4; requires no pip
        out = GPoly(4)
        for e, cc in p.t.items():
            if e[2]:
                raise G5Error("REFUTED", "A2 depends on pip")
            out.iadd(GPoly(4, {(0, e[0], e[1], 0): (cc[0] / 4, cc[1] / 4)}))
        return out
    A = [[at1(e) for e in row] for row in Ah]               # d0 A2 at tau = 1, ring (x, mu, eps, tau)
    zb = [[4, 8, 0, 4], [4, 8, 8, 12], [8, 12, 0, 8]]
    for r0, r1, c0, c1 in zb:
        for i in range(r0, r1):
            for j in range(c0, c1):
                if not A[i][j].is_zero():
                    return "REFUTED", f"endpoint zero block {[r0, r1, c0, c1]} has a nonzero entry", {}
    D = _drop_pip(_restricted(M)["d0"])
    x = GPoly.var(4, 0)
    rd = D.scale(2)
    for a, b in ((4, 8), (8, 12)):
        Mk = [[A[i][j] - (rd if i == j else GPoly(4)) for j in range(a, b)] for i in range(a, b)]
        for Rr, Cc, val in G.minors(Mk, 3):
            if not val.is_zero():
                return "REFUTED", f"rank(D - r d0) > 2 for block {a}..{b - 1}", {}
    light = (x * x - GPoly.const(4, 4)) * (x * x - GPoly.const(4, 4))
    xd = x * D
    for a, b in ((4, 8), (8, 12)):
        det = det_cofactor([[(xd if i == j else GPoly(4)) - A[i][j] for j in range(a, b)] for i in range(a, b)])
        if not (det - D * D * D * D * light).is_zero():
            return "REFUTED", f"det(x d0 - D) != d0^4 (x^2 - 4)^2 for block {a}..{b - 1}", {}
    detX = det_cofactor([[(xd if i == j else GPoly(4)) - A[i][j] for j in range(0, 4)] for i in range(0, 4)])
    q1 = MPoly(4, {})
    for e, cc in qh.t.items():
        q1 = q1 + MPoly(4, {(e[0], e[1], e[2], 0): cc})       # tau = 1
    if not (detX - D * D * D * _g(q1)).is_zero():
        return "REFUTED", "det(x d0 - X) != d0^3 Qhat(x, tau=1): charts disagree", {}
    return "CERTIFIED", ("at tau = 1 (xi' = (2,0,0,0), r = 2), in chart 2: rank(A2 - r) <= 8 and "
                         "d0 det(x - A2) = (x^2 - 4)^4 Qhat(x, 1) with the chart-1 Qhat (cross-chart agreement)"), {}


# ---------------- R4 homogeneity ----------------
def h_g5_homogeneity(c, rep):
    """R4: P and L are homogeneous of degree 1 in xi: Bnum(t xi) = t Bnum(xi), L(t xi) = t L(xi) (t symbolic)."""
    M, names = _model_t(c)
    t = M.V["t"]
    v = M.covector()
    tv = [t * z for z in v]
    if not _eqmat(M.Bnum(tv), mscale(M.Bnum(v), t)):
        return "REFUTED", "d0 P is not homogeneous of degree 1 in xi", {}
    if not _eqmat(M.L(tv), mscale(M.L(v), t)):
        return "REFUTED", "L is not homogeneous of degree 1 in xi", {}
    if not _eqmat(M.C1(tv), mscale(M.C1(v), t)):
        return "REFUTED", "C1 is not homogeneous of degree 1 in xi", {}
    return "CERTIFIED", "P (via d0 P), L and C1 are homogeneous of degree 1 in xi", {}


# ---------------- C5 ----------------
def h_g5_C1square(c, rep):
    """C5: C1(xi)^2 = pip^2 |xi|^2 I4 and tr C1 = 0 (sum over the four spatial xi), so the eigenvalues of C1 are
    +-pip |xi|, each twice; det(x - C1) = (x^2 - pip^2 |xi|^2)^2."""
    M, names = _model(c)
    if M.mode != "general":
        raise G5Error("ERROR", "general mode required")
    v = M.covector()
    C = M.C1(v)
    pip = M.V["pip"]
    nn = GPoly(M.n)
    for z in v:
        nn.iadd(z * z)
    want = _ident(M.n, pip * pip * nn, 4)
    if not _eqmat(mmul(C, C), want):
        return "REFUTED", "C1^2 != pip^2 |xi|^2 I4", {}
    tr = GPoly(M.n)
    for i in range(4):
        tr.iadd(C[i][i])
    if not tr.is_zero():
        return "REFUTED", "tr C1 != 0", {}
    return "CERTIFIED", "C1^2 = pip^2 |xi|^2 I4 and tr C1 = 0", {}


# ---------------- C1 crossing polynomial and y-discriminant ----------------
def h_g5_crossing_poly(c, rep):
    """C1: with Qhat = a2 y^2 + a1 y + a0 (y = x^2; a2 = d0): g := Qhat(x = r) = a2 r^4 + a1 r^2 + a0 equals the claimed
    polynomial; disc_y := a1^2 - 4 a2 a0 equals the claimed product (eps^2 mu^2 D)."""
    M, names = _model(c)
    o = c["objects"]
    qh, d0 = _checked_qhat(c, M)
    a0, a1, a2 = _y_coeffs(qh)
    if not (a2 - MPoly(4, {e: cc for e, cc in d0.t.items()})).is_zero():
        return "REFUTED", "a2 != d0", {}
    t = MPoly.var(4, 3)
    r2 = (MPoly.const(4, 1) + t * t) * (MPoly.const(4, 1) + t * t)
    g = a2 * r2 * r2 + a1 * r2 + a0
    gc = _mp(o["claimed_g"], 4)
    if not (g - gc).is_zero():
        return "REFUTED", "Qhat(r) differs from the claimed crossing polynomial", {}
    disc = a1 * a1 - a2 * a0 * 4
    fs = [_mp(f, 4) for f in o["claimed_disc_factors"]]
    if not fs or not (disc - _product(fs, 4, _F(o["claimed_disc_constant"]))).is_zero():
        return "REFUTED", "disc_y differs from the claimed factorization", {}
    return "CERTIFIED", ("Qhat(r) equals the claimed crossing polynomial g(mu, eps, tau); disc_y = a1^2 - 4 d0 a0 equals "
                         "the claimed product"), {"g_terms": len(g.t), "disc_terms": len(disc.t)}


# ---------------- C3 / C2 critical couplings ----------------
def _to_mu_nu(p):
    """(x, mu, eps, tau) -> (x, mu, nu, tau), nu = eps*mu: mu^a eps^b = mu^(a-b) nu^b; needs a >= b."""
    out = {}
    for e, cc in p.t.items():
        if e[1] < e[2]:
            raise G5Error("ERROR", "monomial not expressible in (mu, nu = eps mu)")
        f = (e[0], e[1] - e[2], e[2], e[3])
        out[f] = out.get(f, Fraction(0)) + cc
    return MPoly(4, out)


def h_g5_critical(c, rep):
    """C3/C2: with nu = eps*mu (nu = 3q - mu), at mu = 0 (Pauli coupling off, q = nu/3 fixed):
    d0 = claimed constant * product of claimed linear factors in nu; at the claimed critical nu_c (a root) and tau0,
    a1 (the y-coefficient of Qhat) is nonzero, so the leading coefficient a2 = d0 vanishes while a1 does not."""
    M, names = _model(c)
    o = c["objects"]
    qh, d0 = _checked_qhat(c, M)
    a0, a1, a2 = _y_coeffs(qh)
    D = _to_mu_nu(MPoly(4, dict(d0.t)))
    D0 = MPoly(4, {e: cc for e, cc in D.t.items() if e[1] == 0})
    fs = [_mp(f, 4) for f in o["claimed_factors_mu0"]]
    if not fs or not (D0 - _product(fs, 4, _F(o["claimed_constant_mu0"]))).is_zero():
        return "REFUTED", "d0 at mu = 0 differs from the claimed product in nu", {}
    nu_c, t0 = _F(o["nu_c"]), _F(o["tau0"])
    if D0.ev([0, 0, nu_c, 0]) != 0:
        return "REFUTED", "nu_c is not a root of d0 at mu = 0", {}
    A1 = _to_mu_nu(a1)
    val = MPoly(4, {e: cc for e, cc in A1.t.items() if e[1] == 0}).ev([0, 0, nu_c, t0])
    if val == 0:
        return "INCONCLUSIVE", "a1 vanishes at the critical point; leading behaviour not determined", {}
    return "CERTIFIED", ("at mu = 0, d0 is the claimed product of linear factors in nu = 3q; at nu_c and tau0, d0 = 0 "
                         "while a1 != 0"), {"a1_at_critical": canon.frac_to_str(val)}


# ---------------- J2/J3/C4 pointwise spectrum ----------------
def _point_A(c, M):
    o = c["objects"]
    R = _restricted(M)
    At, d0 = R["At"], R["d0"]
    pt = o["point"]
    tau0 = _F(pt["tau"])
    eps0 = _F(pt["eps"])
    if "mu" in pt:
        mu0 = _F(pt["mu"])
        if mu0 < 0:
            raise G5Error("ERROR", "branch: mu >= 0")

        def ev(p):
            return gpoly_eval(p, [mu0, eps0, None, tau0])
    else:
        w = _F(pt["mu2"])
        if eps0 != 0:
            raise G5Error("ERROR", "with irrational mu (mu2 given) only eps = 0 is rational")

        def ev(p):
            re = im = Fraction(0)
            for e, cc in p.t.items():
                if e[1]:
                    continue
                if e[0] % 2:
                    raise G5Error("ERROR", "odd mu power at eps = 0")
                f = w ** (e[0] // 2) * tau0 ** e[3]
                re += cc[0] * f
                im += cc[1] * f
            return (re, im)
    dv = ev(d0)
    if dv == (F0, F0):
        raise G5Error("INCONCLUSIVE", "det S0 = 0 at the point (outside the framework)")
    if dv[1] != 0:
        raise G5Error("ERROR", "d0 not real")
    A = [[(ev(e)[0] / dv[0], ev(e)[1] / dv[0]) for e in row] for row in At]
    if 1 - tau0 * tau0 == 0:
        raise G5Error("ERROR", "chart 1 is not valid at tau = +-1")
    return A, 1 + tau0 * tau0


def h_g5_point_spectrum(c, rep):
    """J2/J3/C4: at one exact point, rank sequence rho_k = rank (A - r)^k (k = 0, 1, ...) until it is constant, and
    optionally a Jordan chain (A - r) v2 = v1 != 0, (A - r) v1 = 0. Pointwise only."""
    M, names = _model(c)
    o = c["objects"]
    A, r = _point_A(c, M)
    n = 12
    B = [[(A[i][j][0] - (r if i == j else 0), A[i][j][1]) for j in range(n)] for i in range(n)]
    rho = [n]
    P = [[((Fraction(1) if i == j else F0), F0) for j in range(n)] for i in range(n)]
    for k in range(1, n + 2):
        P = const_mul(P, B)
        rho.append(const_rank(P))
        if rho[-1] == rho[-2]:
            break
    claimed = o.get("claimed_ranks")
    if claimed is not None and claimed != rho:
        return "REFUTED", f"rank sequence is {rho}, not the claim", {"ranks": rho}
    det = {"ranks": rho, "geometric_multiplicity": n - rho[1],
           "weyr": [rho[k - 1] - rho[k] for k in range(1, len(rho)) if rho[k - 1] != rho[k]]}
    ch = o.get("chain")
    if ch is not None:
        v1 = [(_F(a), _F(b)) for a, b in ch["v1"]]
        v2 = [(_F(a), _F(b)) for a, b in ch["v2"]]
        def mv(Mx, v):
            out = []
            for i in range(n):
                s = (F0, F0)
                for j in range(n):
                    p = gmul(Mx[i][j], v[j])
                    s = (s[0] + p[0], s[1] + p[1])
                out.append(s)
            return out
        if all(z == (F0, F0) for z in v1):
            return "REFUTED", "chain vector v1 is zero", det
        if any(z != (F0, F0) for z in mv(B, v1)):
            return "REFUTED", "(A - r) v1 != 0", det
        if mv(B, v2) != v1:
            return "REFUTED", "(A - r) v2 != v1", det
        det["chain"] = "verified"
    return "CERTIFIED", "exact rank sequence of (A - r)^k at the point" + (" and Jordan chain" if ch else ""), det


# ---------------- C1 root location (exact signs in Q(mu_w)) ----------------
def _sgn_qs(a, b, w):
    """sign of a + b*sqrt(w), w > 0 rational (sqrt(w) irrational or not; exact)."""
    if b == 0:
        return (a > 0) - (a < 0)
    if a == 0:
        return (b > 0) - (b < 0)
    if (a > 0) == (b > 0):
        return 1 if a > 0 else -1
    lhs, rhs = a * a, b * b * w
    if lhs == rhs:
        return 0
    return (1 if a > 0 else -1) if lhs > rhs else (1 if b > 0 else -1)


def h_g5_root_location(c, rep):
    """C1 (data): at (eps0, tau0) and the witness mu = +sqrt(mu2), locate the two y-roots of Qhat (y = x^2)
    relative to 0 and r^2 = |xi'|^2, with exact sign decisions in Q(sqrt(mu2)). Neutral labels only."""
    M, names = _model(c)
    o = c["objects"]
    qh, d0 = _checked_qhat(c, M)
    a0, a1, a2 = _y_coeffs(qh)
    w = _F(o["witness_mu2"])
    e0, t0 = _F(o["eps"]), _F(o["tau"])

    def val(p):                                            # -> (A, B) with value A + B*mu, mu^2 = w
        A = B = Fraction(0)
        for e, cc in p.t.items():
            f = cc * e0 ** e[2] * t0 ** e[3]
            k = e[1]
            if k % 2:
                B += f * w ** (k // 2)
            else:
                A += f * w ** (k // 2)
        return A, B

    def mul(u, v):
        return (u[0] * v[0] + u[1] * v[1] * w, u[0] * v[1] + u[1] * v[0])

    def add(u, v, s=1):
        return (u[0] + s * v[0], u[1] + s * v[1])
    A0, A1, A2 = val(a0), val(a1), val(a2)
    sg = lambda u: _sgn_qs(u[0], u[1], w)
    if sg(A2) == 0:
        raise G5Error("INCONCLUSIVE", "d0 = 0 at the point")
    r2 = (1 + t0 * t0) ** 2
    disc = add(mul(A1, A1), mul(A2, A0), -4)
    sd = sg(disc)
    p_at = lambda cst: add(add(mul(A2, (cst * cst, 0)), mul(A1, (cst, 0))), A0)   # Qhat at y = cst
    vert_minus = lambda cst: add((-A1[0], -A1[1]), mul(A2, (2 * cst, 0)), -1)     # -a1 - 2 a2 cst

    def rel(cst):
        """(number of real roots below, equal to, above cst), multiplicity counted; requires disc >= 0."""
        s2 = sg(A2)
        sp_ = s2 * sg(p_at(cst))
        v = sg(vert_minus(cst)) * s2                        # sign(vertex - cst)
        if sd == 0:
            return (2, 0, 0) if v < 0 else ((0, 2, 0) if v == 0 else (0, 0, 2))
        if sp_ < 0:
            return (1, 0, 1)
        if sp_ == 0:
            return (0, 1, 1) if v > 0 else (1, 1, 0)
        return (0, 0, 2) if v > 0 else (2, 0, 0)
    if sd < 0:
        cls = "complex pair (non-real x^2 roots)"
    else:
        b0, e0_, _a0 = rel(Fraction(0))
        _bL, eL, aL = rel(r2)
        n_in = 2 - b0 - e0_ - eL - aL
        cls = f"real; y<0: {b0}; y=0: {e0_}; 0<y<r^2: {n_in}; y=r^2: {eL}; y>r^2: {aL}"
        if sd == 0:
            cls = "double root; " + cls
    claimed = o.get("claimed_class")
    det = {"class": cls, "disc_sign": sd, "Qhat_at_r_sign": sg(p_at(r2)), "d0_sign": sg(A2)}
    if claimed is not None and claimed != cls:
        return "REFUTED", f"root location is '{cls}', not the claim", det
    return "CERTIFIED", "exact root location of Qhat in y = x^2 at the point: " + cls, det


# ---------------- X4 S0 diagonal entries ----------------
def h_g5_S0_entries(c, rep):
    """X4: S0 is diagonal and S0[k][k] = i * c_k * f_k with f_k the claimed det S0 factors and c_k rational
    constants, so each diagonal entry changes sign only across its own factor's zero set (det S0 = 0)."""
    M, names = _model(c)
    o = c["objects"]
    S0 = [[M.to_ray(x) for x in row] for row in M.S_base[0]]
    if any(not S0[i][j].is_zero() for i in range(4) for j in range(4) if i != j):
        return "REFUTED", "S0 is not diagonal", {}
    fs = [_mp(f, 2) for f in o["claimed_factors"]]
    cs = [_F(z) for z in o["claimed_constants"]]
    perm = o["factor_of_entry"]
    if sorted(perm) != [0, 1, 2, 3] or len(fs) != 4 or len(cs) != 4:
        raise G5Error("ERROR", "four factors, four constants, a permutation")
    for k in range(4):
        e = S0[k][k]
        if not e.re().is_zero():
            return "REFUTED", f"S0[{k}][{k}] is not purely imaginary", {}
        im = MPoly(2, {(ee[0], ee[1]): cc for ee, cc in e.im().t.items()})
        if any(ee[2] or ee[3] for ee in e.im().t):
            return "REFUTED", "S0 entry depends on pip or tau", {}
        if not (im - fs[perm[k]] * cs[k]).is_zero():
            return "REFUTED", f"S0[{k}][{k}] != i * c * factor", {}
    return "CERTIFIED", "S0 = i * diag(c_k f_k): each diagonal entry is a constant times one factor of det S0", {}


def h_g5_spectral_parity(c, rep):
    """Qhat (verified) is even in mu alone and in eps alone; with d0 even in each (B15) and the dispersion identity,
    d0 det(x - A) depends on mu and eps only through mu^2 and eps^2 (lam^2 and eps^2). Entrywise A is not even in mu
    (B15); Jordan data under eps -> -eps at fixed mu > 0 are NOT implied."""
    M, names = _model(c)
    o = c["objects"]
    qh, d0 = _checked_qhat(c, M)
    em = (qh - _flip(qh, [1])).is_zero()
    ee = (qh - _flip(qh, [2])).is_zero()
    if o.get("claimed_even_mu") is not None and o["claimed_even_mu"] != em:
        return "REFUTED", f"Qhat even in mu alone: {em}, not the claim", {}
    if o.get("claimed_even_eps") is not None and o["claimed_even_eps"] != ee:
        return "REFUTED", f"Qhat even in eps alone: {ee}, not the claim", {}
    d0e = (d0 - _flip(d0, [1])).is_zero() and (d0 - _flip(d0, [2])).is_zero()
    if not d0e:
        return "REFUTED", "d0 not even in mu and eps separately", {}
    return "CERTIFIED", (f"Qhat even in mu: {em}, even in eps: {ee}; d0 even in both; so the characteristic polynomial "
                         "of A depends only on mu^2 and eps^2" if em and ee else "parity facts as stated"), \
        {"even_mu": em, "even_eps": ee}


HANDLERS_B3 = {
    "g5_spectral_parity": h_g5_spectral_parity,
    "g5_parity": h_g5_parity,
    "g5_zero_blocks": h_g5_zero_blocks,
    "g5_slice_multiplicity": h_g5_slice_multiplicity,
    "g5_endpoint_chart2": h_g5_endpoint_chart2,
    "g5_homogeneity": h_g5_homogeneity,
    "g5_C1square": h_g5_C1square,
    "g5_crossing_poly": h_g5_crossing_poly,
    "g5_critical": h_g5_critical,
    "g5_point_spectrum": h_g5_point_spectrum,
    "g5_root_location": h_g5_root_location,
    "g5_S0_entries": h_g5_S0_entries,
}

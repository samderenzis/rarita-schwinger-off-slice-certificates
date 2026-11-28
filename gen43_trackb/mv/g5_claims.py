"""M-V handlers for the Stage B G-5 claims (M2-B prerequisites). Exact arithmetic only.

Every handler rebuilds the G-5 objects itself (mv/g5.py) from the declared model constants;
the certificate supplies only constants, claimed factorizations / polynomials, zero patterns,
boxes and the claimed variable dependence, and each of these is checked.

Common certificate fields:
  variables: {"names": [...], "branch": ..., "reparametrization": ...}; names must equal the mode's ring.
  objects.mode: "general" | "ray";  objects.model: {"b1": "p/q", "b2": "p/q", "m2": "p/q" (ray only)}
  objects.claimed_dependence (optional): {object name: [variable names]}; must equal M-V's computation.
"""
from fractions import Fraction

from .. import canon
from . import g5 as G
from .gpoly import F0, GPoly, det_cofactor, madd, mconst, mis_zero, mmul, mscale, mzero
from .mpoly import MPoly


class G5Error(Exception):
    def __init__(self, verdict, reason, details=None):
        super().__init__(reason)
        self.verdict, self.reason, self.details = verdict, reason, details or {}


def _F(x):
    return canon.str_to_frac(x)


def _model(c):
    o = c["objects"]
    mode = o.get("mode")
    md = o.get("model")
    if mode not in ("general", "ray") or not isinstance(md, dict):
        raise G5Error("ERROR", "objects.mode must be general|ray and objects.model an object")
    b1, b2 = _F(md["b1"]), _F(md["b2"])
    m2 = _F(md["m2"]) if mode == "ray" else None
    names = c.get("variables", {}).get("names") if isinstance(c.get("variables"), dict) else None
    want = G.GENERAL_VARS if mode == "general" else G.RAY_VARS
    if names != want:
        raise G5Error("ERROR", f"variables.names must be {want} for mode {mode}")
    if mode == "ray":
        br = c["variables"].get("branch")
        if br != "lam=+sqrt(lam2) > 0 <=> mu > 0":
            raise G5Error("ERROR", "ray mode must declare branch 'lam=+sqrt(lam2) > 0 <=> mu > 0'")
    return G.model(mode, b1, b2, m2), want


def _vars_of(objs, names):
    used = set()
    for p in objs:
        used.update(p.vars_used())
    return sorted(names[i] for i in used)


def _check_dependence(c, computed):
    cl = c["objects"].get("claimed_dependence")
    if cl is None:
        return
    if not isinstance(cl, dict):
        raise G5Error("ERROR", "claimed_dependence must be an object")
    for k, v in cl.items():
        if k not in computed:
            raise G5Error("ERROR", f"claimed_dependence names unknown object {k!r}")
        if sorted(v) != computed[k]:
            raise G5Error("REFUTED", f"variable dependence of {k}: claimed {sorted(v)}, computed {computed[k]}",
                          {"computed_dependence": computed})


def _mp(obj, n):
    p = MPoly.from_json(obj)
    if p.n != n:
        raise G5Error("ERROR", f"polynomial must have {n} variables")
    return p


def _product(fs, n, const):
    acc = MPoly.const(n, const)
    for f in fs:
        acc = acc * f
    return acc


def _g(p):
    return GPoly.from_mpoly(p)


def _eqmat(A, B):
    return all((a - b).is_zero() for ra, rb in zip(A, B) for a, b in zip(ra, rb))


def _flat(M):
    return [x for row in M for x in row]


# ---------------- cached heavy objects ----------------
_CACHE = {}


def _chart(M):
    key = ("chart", id(M))
    if key in _CACHE:
        return _CACHE[key]
    v = M.covector()
    L = M.L(v)
    n = M.n
    L1 = [row[0:4] for row in L]
    L234 = [row[4:16] for row in L]
    t = M.V["tau"]
    one = GPoly.const(n, 1)
    delta = (one - t * t) * (one - t * t)
    top = mscale(mmul(L1, L234), Fraction(-1))
    K = top + [[delta.copy() if i == j else GPoly(n) for j in range(12)] for i in range(12)]
    out = (v, L, L1, delta, K)
    _CACHE[key] = out
    return out


def _restricted(M):
    key = ("restricted", id(M))
    if key in _CACHE:
        return _CACHE[key]
    v, L, L1, delta, K = _chart(M)
    B = M.Bnum(v)
    N = mmul(mconst(M.n, M.MMinv), mmul(B, K))
    Ah = N[4:16]
    lhs = mmul(K, Ah)
    rhs = mscale(N, delta)
    pk_ok = _eqmat(lhs, rhs)
    # to ray coordinates and exact division by delta
    Nr = M.mat_to_ray(N)
    Ahr = Nr[4:16]
    dr = M.to_ray(delta).re()
    At = []
    for row in Ahr:
        out = []
        for e in row:
            re, im = e.re(), e.im()
            qre = re.exact_div(dr) if not re.is_zero() else re
            qim = im.exact_div(dr) if not im.is_zero() else im
            g = GPoly(4, {k: (val, F0) for k, val in qre.t.items()})
            g.iadd(GPoly(4, {k: (F0, val) for k, val in qim.t.items()}))
            out.append(g)
        At.append(out)
    d0 = M.to_ray(M.d0_base)
    res = {"pk_ok": pk_ok, "At": At, "d0": d0, "delta_ray": M.to_ray(delta), "Nr": Nr, "B": B}
    _CACHE[key] = res
    return res


def _drop_pip(p):
    """(mu, eps, pip, tau) -> (x, mu, eps, tau) with x = 0 exponent; requires no pip."""
    def fn(e, c):
        if e[2]:
            raise G5Error("REFUTED", "object depends on pip")
        return (0, e[0], e[1], e[3]), c
    return p.remap(4, fn)


def _zero_blocks(At, blocks):
    if not isinstance(blocks, list) or not blocks:
        raise G5Error("ERROR", "zero_blocks must be a non-empty list")
    for b in blocks:
        if not (isinstance(b, list) and len(b) == 4 and all(isinstance(z, int) and not isinstance(z, bool) for z in b)):
            raise G5Error("ERROR", "each zero block is [row0, row1, col0, col1] (half-open)")
        r0, r1, c0, c1 = b
        if not (0 <= r0 < r1 <= 12 and 0 <= c0 < c1 <= 12):
            raise G5Error("ERROR", "zero block out of range")
        for i in range(r0, r1):
            for j in range(c0, c1):
                if not At[i][j].is_zero():
                    return False, b
    return True, None


REQ_ZERO = [[0, 4, 4, 12], [8, 12, 0, 8]]


# ---------------- handlers ----------------
def h_g5_clifford(c, rep):
    o = c["objects"]
    ok_c = G.clifford_ok()
    MM = G.MM_const()
    ok_sign = MM == G.MM_code_def()
    d = G.const_det(MM)
    want = (_F(o["claimed_det_M"]), F0)
    det_ok = d == want
    det = {"det_M": [canon.frac_to_str(d[0]), canon.frac_to_str(d[1])]}
    if not ok_c:
        return "REFUTED", "Clifford relations {G^a, G^b} = 2 eta^ab I fail", det
    if not ok_sign:
        return "REFUTED", "M = Gamma^{0ak} does not equal -Mmat (code sign convention)", det
    if not det_ok:
        return "REFUTED", "det M differs from the claimed value", det
    return "CERTIFIED", "Clifford relations hold; M = Gamma^{0ak} = -Mmat; det M equals the claim", det


def h_g5_LLdag(c, rep):
    M, names = _model(c)
    v = M.covector()
    L = M.L(v)
    Ld = [[L[i][j].conj() for i in range(4)] for j in range(16)]
    LLd = mmul(L, Ld)
    nn = GPoly(M.n)
    for x in v:
        nn.iadd(x * x)
    f = _F(c["objects"]["claimed_factor"])
    want = [[nn.scale(f) if i == j else GPoly(M.n) for j in range(4)] for i in range(4)]
    ok = _eqmat(LLd, want)
    comp = {"L": _vars_of(_flat(L), M.base)}
    _check_dependence(c, comp)
    return ("CERTIFIED" if ok else "REFUTED"), ("L L^dag = %s |xi|^2 I4 exactly (xi real)" % c["objects"]["claimed_factor"]
                                                if ok else "L L^dag differs from the claim"), {"computed_dependence": comp}


def h_g5_reduction(c, rep):
    M, names = _model(c)
    if M.mode != "general":
        raise G5Error("ERROR", "reduction identity is checked in general mode (symbolic xi, pip, m, lt, eps)")
    v = M.covector()
    L = M.L(v)
    B = M.Bnum(v)
    lhs = mmul(L, mmul(mconst(M.n, M.MMinv), B))       # L * (d0 P)
    rhs = mscale(mmul(M.C1(v), L), M.d0_base)           # d0 * C1 * L
    ok = _eqmat(lhs, rhs)
    comp = {"L": _vars_of(_flat(L), M.base), "C1": _vars_of(_flat(M.C1(v)), M.base),
            "d0P": _vars_of(_flat(B), M.base)}
    _check_dependence(c, comp)
    return ("CERTIFIED" if ok else "REFUTED"), ("L (d0 P) = d0 C1 L identically, hence L P = C1 L wherever d0 != 0"
                                                if ok else "L P - C1 L is not identically zero"), {"computed_dependence": comp}


def _d0_checks(c, M):
    o = c["objects"]
    S0 = [[M.to_ray(x) for x in row] for row in M.S_base[0]] if M.mode == "ray" else M.S_base[0]
    if o.get("claimed_diagonal_S0"):
        if any(not S0[i][j].is_zero() for i in range(4) for j in range(4) if i != j):
            raise G5Error("REFUTED", "S0 is not diagonal")
    d0 = M.to_ray(M.d0_base) if M.mode == "ray" else M.d0_base
    if not d0.im().is_zero():
        raise G5Error("REFUTED", "det S0 is not real")
    if M.mode != "ray":
        raise G5Error("ERROR", "det S0 factor claims are made in ray mode (mu, eps)")
    used = d0.vars_used()
    if any(i not in (0, 1) for i in used):
        raise G5Error("REFUTED", "det S0 depends on more than (mu, eps)")
    def fn(e, cc):
        return (e[0], e[1]), cc
    d2 = d0.remap(2, fn).re()
    fs = [_mp(f, 2) for f in o["claimed_factors"]]
    if not fs:
        raise G5Error("ERROR", "claimed_factors must be non-empty")
    if not (d2 - _product(fs, 2, _F(o["claimed_constant"]))).is_zero():
        raise G5Error("REFUTED", "det S0 differs from the claimed factorization")
    comp = {"S0": _vars_of(_flat(S0), names_ray()), "detS0": _vars_of([d0], names_ray())}
    _check_dependence(c, comp)
    return d2, fs, comp


def names_ray():
    return G.RAY_VARS


def h_g5_detS0(c, rep):
    M, names = _model(c)
    d2, fs, comp = _d0_checks(c, M)
    sym = (d2 - _flip2(d2)).is_zero()
    even_mu = (d2 - _flip_mu(d2)).is_zero()
    return "CERTIFIED", "det S0 equals the claimed product of factors (exact, real, depends on mu, eps only)", \
        {"computed_dependence": comp, "invariant_mu_eps_flip": sym, "even_in_mu": even_mu}


def _flip2(p):
    return MPoly(p.n, {e: (-cc if (e[0] + e[1]) % 2 else cc) for e, cc in p.t.items()})


def _flip_mu(p):
    return MPoly(p.n, {e: (-cc if e[0] % 2 else cc) for e, cc in p.t.items()})


def h_g5_detS0_box(c, rep):
    from .boxcheck import box_from_json, prove_nonneg
    M, names = _model(c)
    d2, fs, comp = _d0_checks(c, M)
    box = box_from_json(c["domain"])
    if len(box) != 2:
        raise G5Error("ERROR", "domain must be a box in (mu, eps)")
    signs = c["objects"].get("factor_signs")
    if not isinstance(signs, list) or len(signs) != len(fs) or any(s not in (">0", "<0") for s in signs):
        raise G5Error("ERROR", "factor_signs: one strict sign per factor")
    depth = c["objects"].get("max_depth", 6)
    if isinstance(depth, bool) or not isinstance(depth, int) or not 0 <= depth <= 24:
        raise G5Error("ERROR", "max_depth out of range")
    res = []
    for f, s in zip(fs, signs):
        q = f if s == ">0" else -f
        st, info = prove_nonneg(q, box, strict=True, max_depth=depth)
        res.append(st)
        if st == "REFUTED":
            return "REFUTED", "a factor of det S0 fails its sign on the box", {"factor_status": res}
        if st != "PROVEN":
            return "INCONCLUSIVE", "a factor sign is not proven on the whole box", {"factor_status": res}
    return "CERTIFIED", "every factor of det S0 has its strict sign on the whole box, so det S0 != 0 there", \
        {"factor_status": res, "computed_dependence": comp}


def h_g5_ray_chart(c, rep):
    M, names = _model(c)
    if M.mode != "ray":
        raise G5Error("ERROR", "ray mode required")
    v, L, L1, delta, K = _chart(M)
    o = c["objects"]
    fs = [_mp(f, 4) for f in o["claimed_delta_factors"]]
    if not fs:
        raise G5Error("ERROR", "claimed_delta_factors must be non-empty")
    dr = M.to_ray(delta).re()
    if not (dr - _product(fs, 4, 1)).is_zero():
        return "REFUTED", "chart denominator differs from the claimed factorization", {}
    L1sq = mmul(L1, L1)
    if not _eqmat(L1sq, [[delta if i == j else GPoly(M.n) for j in range(4)] for i in range(4)]):
        return "REFUTED", "L1^2 != delta I4", {}
    if not mis_zero(mmul(L, K)):
        return "REFUTED", "L K != 0", {}
    for i in range(12):
        for j in range(12):
            want = delta if i == j else GPoly(M.n)
            if not (K[4 + i][j] - want).is_zero():
                return "REFUTED", "rows 4..15 of K are not delta I12", {}
    comp = {"K": _vars_of([M.to_ray(x) for x in _flat(K)], names), "delta": _vars_of([M.to_ray(delta)], names),
            "L": _vars_of([M.to_ray(x) for x in _flat(L)], names)}
    _check_dependence(c, comp)
    return "CERTIFIED", ("K = [-L1 L234; delta I12] with L1^2 = delta I4 and L K = 0 identically; rows 4..15 are "
                         "delta I12, so rank K = 12 wherever delta != 0, and with rank L = 4 the columns of K span ker L"), \
        {"computed_dependence": comp}


def h_g5_restricted(c, rep):
    M, names = _model(c)
    if M.mode != "ray":
        raise G5Error("ERROR", "ray mode required")
    R = _restricted(M)
    if not R["pk_ok"]:
        return "REFUTED", "K Ahat != delta N: P K = K A fails", {}
    At = R["At"]
    if any(e.vars_used() and 2 in e.vars_used() for row in At for e in row):
        return "REFUTED", "A depends on pip", {}
    ok, blk = _zero_blocks(At, c["objects"].get("zero_blocks"))
    if not ok:
        return "REFUTED", f"claimed zero block {blk} has a nonzero entry", {}
    # parity facts about A (U6)
    flat = [e for row in At for e in row]
    inv_flip = all(all(((k[0] + k[1]) % 2 == 0) for k in e.t) for e in flat)
    has_odd_mu = any(k[0] % 2 for e in flat for k in e.t)
    claims = c["objects"].get("claimed_parity", {})
    if claims.get("invariant_mu_eps_flip") is not None and claims["invariant_mu_eps_flip"] != inv_flip:
        return "REFUTED", "claimed (mu, eps) -> (-mu, -eps) invariance of d0*A is wrong", {}
    if claims.get("has_odd_mu_terms") is not None and claims["has_odd_mu_terms"] != has_odd_mu:
        return "REFUTED", "claimed odd-mu content of d0*A is wrong", {}
    comp = {"d0A": _vars_of(flat, names), "d0": _vars_of([R["d0"]], names),
            "d0P_numerator": _vars_of([M.to_ray(x) for x in _flat(R["B"])], names)}
    _check_dependence(c, comp)
    digest = canon.sha256_bytes(canon.to_bytes([[{"re": e.re().to_json(), "im": e.im().to_json()} for e in row] for row in At]))
    return "CERTIFIED", ("P K = K A exactly with A = (Ahat/delta)/d0, Ahat = rows 4..15 of M^-1 (d0 P) K; "
                         "d0 A is polynomial, independent of pip, with the claimed zero blocks"), \
        {"computed_dependence": comp, "d0A_sha256": digest, "invariant_mu_eps_flip": inv_flip, "has_odd_mu_terms": has_odd_mu}


def h_g5_R8(c, rep):
    M, names = _model(c)
    R = _restricted(M)
    At, d0 = R["At"], R["d0"]
    ok, blk = _zero_blocks(At, REQ_ZERO)
    if not ok:
        return "REFUTED", "zero pattern needed for the block rank bound fails", {}
    t = GPoly.var(4, 3)
    r = GPoly.const(4, 1) + t * t
    rd0 = r * d0
    for (a, b) in ((0, 4), (8, 12)):
        Mk = [[At[i][j] - (rd0 if i == j else GPoly(4)) for j in range(a, b)] for i in range(a, b)]
        for Rr, Cc, val in G.minors(Mk, 3):
            if not val.is_zero():
                return "REFUTED", f"a 3x3 minor of block {a}..{b - 1} of d0(A - r) is nonzero", {"rows": list(Rr), "cols": list(Cc)}
    return "CERTIFIED", ("rows 0..3 of A - r are supported in columns 0..3 and rows 8..11 in columns 8..11; the 4x4 "
                         "diagonal blocks 0..3 and 8..11 of A - r have rank <= 2 identically (all 3x3 minors vanish), "
                         "so rank M_r <= 2 + 4 + 2 = 8 wherever d0 != 0 (r = |xi'| = 1 + tau^2)"), {}


def h_g5_dispersion(c, rep):
    M, names = _model(c)
    R = _restricted(M)
    At, d0 = R["At"], R["d0"]
    ok, blk = _zero_blocks(At, REQ_ZERO)
    if not ok:
        return "REFUTED", "zero pattern needed for the block factorization fails", {}
    X = [[_drop_pip(e) for e in row] for row in At]      # ring (x, mu, eps, tau)
    D = _drop_pip(d0)
    x = GPoly.var(4, 0)
    t = GPoly.var(4, 3)
    r = GPoly.const(4, 1) + t * t
    xd = x * D
    qh = MPoly.from_json(c["objects"]["claimed_Qhat"])
    if qh.n != 4:
        raise G5Error("ERROR", "claimed_Qhat must be in (x, mu, eps, tau)")
    if any(e[0] % 2 for e in qh.t):
        return "REFUTED", "claimed Qhat is not even in x", {}
    lc = MPoly(4, {e: cc for e, cc in qh.t.items() if e[0] == 4})
    lcd = MPoly(4, {(4,) + e[1:]: cc for e, cc in D.re().t.items()})
    if max((e[0] for e in qh.t), default=0) != 4 or not (lc - lcd).is_zero():
        return "REFUTED", "claimed Qhat does not have degree 4 in x with leading coefficient d0", {}
    light = (x - r) * (x - r) * (x + r) * (x + r)
    d0_4 = D * D * D * D
    out = {}
    for name, (a, b) in (("block0", (0, 4)), ("block1", (4, 8)), ("block2", (8, 12))):
        Mk = [[(xd if i == j else GPoly(4)) - X[i][j] for j in range(a, b)] for i in range(a, b)]
        out[name] = det_cofactor(Mk)
    if not (out["block0"] - d0_4 * light).is_zero() or not (out["block2"] - d0_4 * light).is_zero():
        return "REFUTED", "outer blocks: det(x d0 - d0A_kk) != d0^4 (x^2 - r^2)^2", {}
    if not (out["block1"] - D * D * D * _g(qh)).is_zero():
        return "REFUTED", "middle block: det(x d0 - d0A_11) != d0^3 Qhat", {}
    comp = {"Qhat": sorted({["x", "mu", "eps", "tau"][i] for e in qh.t for i, k in enumerate(e) if k})}
    cl = c["objects"].get("claimed_dependence")
    if cl is not None and sorted(cl.get("Qhat", [])) != comp["Qhat"]:
        return "REFUTED", "claimed dependence of Qhat is wrong", {"computed_dependence": comp}
    return "CERTIFIED", ("block-triangular A gives det(x - A) = det(x - A00) det(x - A11) det(x - A22), and exactly "
                         "d0 det(x - A) = (x^2 - r^2)^4 Qhat(x) wherever d0 != 0, with Qhat even in x and lc_x Qhat = d0"), \
        {"computed_dependence": comp}


def _sub_mu2(p, mu_pos, w):
    """Substitute mu^2 = w (exact) in an MPoly; every mu exponent must be even. Drops the mu variable slot (sets 0)."""
    out = {}
    for e, cc in p.t.items():
        a = e[mu_pos]
        if a % 2:
            raise G5Error("INCONCLUSIVE", "odd power of mu present; witness value mu_w is irrational")
        f = list(e)
        f[mu_pos] = 0
        f = tuple(f)
        out[f] = out.get(f, Fraction(0)) + cc * w ** (a // 2)
    return MPoly(p.n, out)


def h_g5_frozen_consistency(c, rep):
    """Ties the transcription to values RECORDED in the frozen bundle (read as text; no frozen code run).

    (1) RESTRICTED_SYMBOL_PROOF R6: at the witness (lam^2 = 1/2, i.e. mu^2 = 6 m^2 / 2), lc_x(Q) is a constant
        multiple of (9803576 eps^2 - 763140625)(39214304 eps^2 - 4014616321); here lc_x(Qhat) = d0.
    (2) JORDAN_STRUCTURE_COMPLETE: at the slice crossing (eps = 0, s* = 20/99 <-> tau = 1/10) the light eigenvalue
        has alg 6 = 4 + 2, i.e. Qhat has a double root at x = |xi'| = 1 + tau^2.
    The middle-block identity det(x d0 - d0A_11) = d0^3 Qhat is re-checked here so that Qhat is the M-V-bound one."""
    M, names = _model(c)
    o = c["objects"]
    w = _F(o["witness_mu2"])
    if w != 3 * M.m2:
        raise G5Error("ERROR", "witness_mu2 must equal 6 m^2 lam^2 with lam^2 = 1/2, i.e. 3 m^2")
    R = _restricted(M)
    At, d0 = R["At"], R["d0"]
    D = _drop_pip(d0)
    X = [[_drop_pip(e) for e in row] for row in At]
    x = GPoly.var(4, 0)
    xd = x * D
    qh = MPoly.from_json(o["claimed_Qhat"])
    if qh.n != 4:
        raise G5Error("ERROR", "claimed_Qhat must be in (x, mu, eps, tau)")
    mid = det_cofactor([[(xd if i == j else GPoly(4)) - X[i][j] for j in range(4, 8)] for i in range(4, 8)])
    if not (mid - D * D * D * _g(qh)).is_zero():
        return "REFUTED", "middle block: det(x d0 - d0A_11) != d0^3 Qhat", {}
    # (1) leading coefficient at the witness
    d0w = _sub_mu2(D.re(), 1, w)                                   # ring (x, mu, eps, tau), only eps left
    fz = [_mp(f, 4) for f in o["frozen_lc_factors"]]
    kconst = _F(o["claimed_constant"])
    lc_ok = (d0w - _product(fz, 4, kconst)).is_zero()
    # (2) slice double root
    t0, e0 = _F(o["slice_tau"]), _F(o["slice_eps"])
    r0 = 1 + t0 * t0
    def at_slice(p):
        q = _sub_mu2(p, 1, w)
        return q.ev([r0, 0, e0, t0])
    q0 = at_slice(qh)
    q1 = at_slice(qh.deriv(0))
    q2 = at_slice(qh.deriv(0).deriv(0))
    det = {"lc_matches_frozen": lc_ok, "Qhat(r)": canon.frac_to_str(q0), "dQhat/dx(r)": canon.frac_to_str(q1),
           "d2Qhat/dx2(r)": canon.frac_to_str(q2)}
    if not lc_ok:
        return "REFUTED", "d0 at the witness is not the claimed multiple of the frozen lc_x(Q)", det
    if q0 != 0 or q1 != 0 or q2 == 0:
        return "REFUTED", "Qhat does not have an exact double root at the slice crossing", det
    return "CERTIFIED", ("matches frozen records: d0 at the witness = constant * frozen lc_x(Q); Qhat has an exact double "
                         "root at x = |xi'| at the slice crossing (tau = 1/10, eps = 0), i.e. alg = 4 + 2 = 6"), det


CONTEXT = {"input_bytes": None}   # set by verifier.verify for one call: {name: M0-verified bytes}


def _frozen_json(name):
    ib = CONTEXT.get("input_bytes")
    if not ib or name not in ib:
        raise G5Error("INCONCLUSIVE", f"frozen data {name!r} not available as M0-verified bytes")
    import json
    return json.loads(ib[name].decode("utf-8"))


def _gq(re, im):
    return (_F(re), _F(im))


def h_g5_frozen_matrix(c, rep):
    """Entry-level comparison with the frozen recorded matrix M(tau, eta) = Dn (P(xi) - |xi|) K(s)
    (data/m2_extended_certificate.json, read from M0-verified bytes; no frozen code run).

    With xi' = (1 - tau^2) xi, P(xi') = (1 - tau^2) P(xi), |xi'| = (1 - tau^2)|xi| and
    Ktil := (1 - tau^2) K(s) (entries a (1 - tau^2) + 2 b tau, polynomial), the frozen definition gives
        M_frozen = Dn / (1 - tau^2)^2 * (P(xi') - |xi'|) Ktil = c * [ (d0 P(xi') - |xi'| d0) Ktil ]_witness
    when d0 at the witness equals Dn / (1 - tau^2)^2 up to the constant 1/c. M-V maps its own polynomial to
    (tau, eta) at the witness (mu^2 = 3 m^2, eps*mu = eta/11912; pip = 1/2) and requires exact equality."""
    M, names = _model(c)
    o = c["objects"]
    w = _F(o["witness_mu2"])
    if w != 3 * M.m2:
        raise G5Error("ERROR", "witness_mu2 must equal 3 m^2 (lam^2 = 1/2)")
    eta_scale = _F(o["eta_per_eps_mu"])
    pipv = _F(o["pip"])
    fz = _frozen_json(o["frozen_file"])
    FM, FK = fz["M"], fz["K"]
    if len(FM) != 16 or len(FK) != 16 or any(len(r) != 12 for r in FM) or any(len(r) != 12 for r in FK):
        raise G5Error("ERROR", "frozen M and K must be 16 x 12")
    v = M.covector()
    B = M.Bnum(v)
    G = mmul(mconst(M.n, M.MMinv), B)                  # d0 P(xi') in the base ring
    t = M.V["tau"]
    n = M.n
    one = GPoly.const(n, 1)
    r = one + t * t
    d0 = M.d0_base
    T = [[G[i][j] - (r * d0 if i == j else GPoly(n)) for j in range(16)] for i in range(16)]
    omt = one - t * t
    Kt = [[omt.scale(_gq(e[0], e[1])) + t.scale(2).scale(_gq(e[2], e[3])) for e in row] for row in FK]
    Y = mmul(T, Kt)
    cc = _gq(o["claimed_constant"][0], o["claimed_constant"][1])
    # map base ring (m, lt, eps, pip, tau) -> (tau, eta) at the witness
    m2 = M.m2

    def to_te(p):
        out = {}
        for e, cf in p.t.items():
            a_m, b_lt, c_eps, d_pip, t_tau = e
            if (a_m - b_lt) % 2:
                raise G5Error("ERROR", "odd m/lt monomial")
            # m^a lt^b = (m^2)^((a-b)/2) mu^b ; mu^b eps^c needs b >= c and b - c even
            if b_lt < c_eps or (b_lt - c_eps) % 2:
                raise G5Error("ERROR", "monomial mu^%d eps^%d is not expressible in (mu^2, eps*mu)" % (b_lt, c_eps))
            f = m2 ** ((a_m - b_lt) // 2) * w ** ((b_lt - c_eps) // 2) * (Fraction(1) / eta_scale) ** c_eps * pipv ** d_pip
            k = (t_tau, c_eps)
            prev = out.get(k, (Fraction(0), F0))
            out[k] = (prev[0] + cf[0] * f, prev[1] + cf[1] * f)
        return {k: val for k, val in out.items() if val[0] or val[1]}

    bad = []
    for i in range(16):
        for j in range(12):
            mine = to_te(Y[i][j])
            mine = {k: (cc[0] * val[0] - cc[1] * val[1], cc[0] * val[1] + cc[1] * val[0]) for k, val in mine.items()}
            mine = {k: val for k, val in mine.items() if val[0] or val[1]}
            theirs = {}
            for ti, ej, re, im in FM[i][j]:
                key = (int(ti), int(ej))
                if key in theirs:
                    raise G5Error("ERROR", "duplicate term in frozen M")
                val = _gq(re, im)
                if val[0] or val[1]:
                    theirs[key] = val
            if mine != theirs:
                bad.append([i, j])
                if len(bad) >= 5:
                    break
        if len(bad) >= 5:
            break
    if bad:
        return "REFUTED", "M-V's Dn (P - |xi|) K differs from the frozen recorded M(tau, eta)", {"first_mismatches": bad}
    return "CERTIFIED", ("M-V's own (P(xi') - |xi'|) Ktil at the witness equals the frozen recorded M(tau, eta) entry by "
                         "entry (all 192 entries), with the claimed constant"), {}


# ---------------- B2: general charts, ray chart 2, rotation equivariance ----------------
def _ident(n, scal, k):
    return [[scal.copy() if i == j else GPoly(n) for j in range(k)] for i in range(k)]


def h_g5_general_charts(c, rep):
    """For each pivot block k: L_k^2 = delta_k I4 with delta_k = |xi|^2 - xi_k^2, K_k = chart(L, k) has
    L K_k = 0 and delta_k I12 on its non-pivot rows, so K_k spans ker L wherever delta_k != 0.
    Coverage: the claimed cover's deltas sum to sum_j c_j xi_j^2 with every c_j > 0 (no cross terms), so for
    real xi != 0 at least one delta_k > 0."""
    M, names = _model(c)
    if M.mode != "general":
        raise G5Error("ERROR", "general mode required")
    o = c["objects"]
    piv = o.get("pivots")
    cover = o.get("cover")
    if (not isinstance(piv, list) or not piv or any(p not in (0, 1, 2, 3) for p in piv) or len(set(piv)) != len(piv)
            or not isinstance(cover, list) or not cover or any(p not in piv for p in cover)):
        raise G5Error("ERROR", "pivots: distinct block indices 0..3; cover: a non-empty subset of pivots")
    v = M.covector()
    L = M.L(v)
    n = M.n
    deltas = {}
    for k in piv:
        K, Lk, LkLk, delta, rest = G.chart(L, k, n)
        want = GPoly(n)
        for j in range(4):
            if j != k:
                want.iadd(v[j] * v[j])
        if not (delta - want).is_zero():
            return "REFUTED", f"delta_{k} is not |xi|^2 - xi_{k}^2", {}
        if not _eqmat(LkLk, _ident(n, delta, 4)):
            return "REFUTED", f"L_{k}^2 != delta_{k} I4", {}
        if not mis_zero(mmul(L, K)):
            return "REFUTED", f"L K_{k} != 0", {}
        deltas[k] = delta
    tot = GPoly(n)
    for k in cover:
        tot.iadd(deltas[k])
    xi_pos = [M.base.index("xi%d" % j) for j in (1, 2, 3, 4)]
    coeffs = {}
    for e, cf in tot.t.items():
        nz = [i for i, kk in enumerate(e) if kk]
        if len(nz) != 1 or nz[0] not in xi_pos or e[nz[0]] != 2 or cf[1] != 0:
            return "REFUTED", "sum of the cover's deltas is not a diagonal quadratic form in xi", {}
        coeffs[nz[0]] = cf[0]
    if len(coeffs) != 4 or any(cv <= 0 for cv in coeffs.values()):
        return "REFUTED", "sum of the cover's deltas is not positive definite", {}
    comp = {"K_%d" % k: _vars_of(_flat(G.chart(L, k, n)[0]), M.base) for k in piv}
    _check_dependence(c, comp)
    return "CERTIFIED", ("for each pivot k, L_k^2 = (|xi|^2 - xi_k^2) I4 and L K_k = 0 with delta_k I12 on the other "
                         "rows; the cover's deltas sum to a positive definite diagonal form, so every real xi != 0 "
                         "has a chart with rank K = 12 and span K = ker L"), {"computed_dependence": comp}


def h_g5_ray_chart2(c, rep):
    """Pivot block 2 (index 1) on the homogeneous ray: delta_2 = (1 + tau^2)^2 > 0 for all real tau, including
    tau = +-1 where chart 1 degenerates. Checks L_2^2 = delta_2 I4, L K_2 = 0, and P K_2 = K_2 A_2 in the form
    K_2 Ahat_2 = delta_2 N_2, N_2 = M^-1 (d0 P) K_2, Ahat_2 = the non-pivot rows of N_2."""
    M, names = _model(c)
    if M.mode != "ray":
        raise G5Error("ERROR", "ray mode required")
    o = c["objects"]
    v = M.covector()
    L = M.L(v)
    n = M.n
    K, Lk, LkLk, delta, rest = G.chart(L, 1, n)
    fs = [_mp(f, 4) for f in o["claimed_delta_factors"]]
    if not fs:
        raise G5Error("ERROR", "claimed_delta_factors must be non-empty")
    one_tau2 = MPoly(4, {(0, 0, 0, 0): 1, (0, 0, 0, 2): 1})
    if any(not (f - one_tau2).is_zero() for f in fs):
        return "REFUTED", "each claimed factor must be exactly 1 + tau^2 (positive for real tau)", {}
    if not (M.to_ray(delta).re() - _product(fs, 4, 1)).is_zero() or not M.to_ray(delta).im().is_zero():
        return "REFUTED", "delta_2 differs from the claimed factorization", {}
    if not _eqmat(LkLk, _ident(n, delta, 4)):
        return "REFUTED", "L_2^2 != delta_2 I4", {}
    if not mis_zero(mmul(L, K)):
        return "REFUTED", "L K_2 != 0", {}
    B = M.Bnum(v)
    N = mmul(mconst(n, M.MMinv), mmul(B, K))
    Ah = [N[r] for r in rest]
    if not _eqmat(mmul(K, Ah), mscale(N, delta)):
        return "REFUTED", "K_2 Ahat_2 != delta_2 N_2: P K_2 = K_2 A_2 fails", {}
    comp = {"K_2": _vars_of([M.to_ray(x) for x in _flat(K)], names)}
    _check_dependence(c, comp)
    return "CERTIFIED", ("chart 2 on the ray: delta_2 = (1 + tau^2)^2 > 0 for all real tau, L K_2 = 0, rank K_2 = 12, "
                         "and P K_2 = K_2 A_2 with A_2 = Ahat_2/(delta_2 d0); valid on the closed ray, tau = +-1 included"), \
        {"computed_dependence": comp}


def h_g5_rotation(c, rep):
    """Rotation equivariance in the (1,2) and (3,4) planes of xi, with t = tan(theta/2) symbolic:
      Rn = (1 + t^2) R (polynomial), Sn = I - t Gamma^i Gamma^j, Shat_n = Rn (x) Sn (16 x 16):
      (1) M^-1 (d0 P)(Rn xi) Shat_n = (1 + t^2) Shat_n M^-1 (d0 P)(xi)    [P(R xi) = Shat P(xi) Shat^-1]
      (2) L(Rn xi) Shat_n = (1 + t^2)^2 Sn L(xi)                          [Shat ker L(xi) = ker L(R xi)]
      (3) C1(Rn xi) Sn = (1 + t^2) Sn C1(xi)
      (4) Sn (I + t Gamma^i Gamma^j) = (1 + t^2) I and Rn Rn^T = (1 + t^2)^2 I  (invertible for real t)
    Identities in (m, lt, eps, pip, xi, t); the background F lies in the (1,2) and (3,4) planes."""
    M, names = _model_t(c)
    o = c["objects"]
    planes = o.get("planes")
    if (not isinstance(planes, list) or not planes
            or any(not (isinstance(p, list) and len(p) == 2 and all(isinstance(z, int) and not isinstance(z, bool) for z in p)
                        and 0 <= p[0] < p[1] <= 3) for p in planes)):
        raise G5Error("ERROR", "planes: list of [i, j] with 0 <= i < j <= 3 (xi indices)")
    sgn = o.get("spinor_sign")
    if sgn not in ("-", "+"):
        raise G5Error("ERROR", "spinor_sign must be '-' (Sn = I - t G^i G^j) or '+'")
    n = M.n
    t = M.V["t"]
    one = GPoly.const(n, 1)
    s2 = one + t * t
    v = M.covector()
    B0 = mmul(mconst(n, M.MMinv), M.Bnum(v))
    L0 = M.L(v)
    C0 = M.C1(v)
    for (i, j) in planes:
        Rn = [[s2.copy() if a == b else GPoly(n) for b in range(4)] for a in range(4)]
        Rn[i][i] = one - t * t
        Rn[j][j] = one - t * t
        Rn[i][j] = t.scale(-2)
        Rn[j][i] = t.scale(2)
        GiGj = G._cm(G.GAMMA[i + 1], G.GAMMA[j + 1])
        X = mconst(n, GiGj)
        sg = (Fraction(-1), F0) if sgn == "-" else None
        sp_ = None if sgn == "-" else (Fraction(-1), F0)
        Sn = madd(_ident(n, one, 4), mscale(X, t), sg)
        Sp = madd(_ident(n, one, 4), mscale(X, t), sp_)
        if not _eqmat(mmul(Sn, Sp), _ident(n, s2, 4)):
            return "REFUTED", "Sn is not invertible as claimed", {}
        RnT = [[Rn[b][a] for b in range(4)] for a in range(4)]
        if not _eqmat(mmul(Rn, RnT), _ident(n, s2 * s2, 4)):
            return "REFUTED", "Rn is not (1 + t^2) times a rotation", {}
        Sh = mzero(n, 16, 16)
        for a in range(4):
            for b in range(4):
                if Rn[a][b].is_zero():
                    continue
                for p in range(4):
                    for q in range(4):
                        if not Sn[p][q].is_zero():
                            Sh[4 * a + p][4 * b + q] = Rn[a][b] * Sn[p][q]
        vR = [GPoly(n) for _ in range(4)]
        for a in range(4):
            for b in range(4):
                vR[a].iadd(Rn[a][b] * v[b])
        BR = mmul(mconst(n, M.MMinv), M.Bnum(vR))
        if not _eqmat(mmul(BR, Sh), mscale(mmul(Sh, B0), s2)):
            return "REFUTED", f"P is not rotation-equivariant in plane {i + 1}{j + 1}", {}
        if not _eqmat(mmul(M.L(vR), Sh), mscale(mmul(Sn, L0), s2 * s2)):
            return "REFUTED", f"L is not rotation-equivariant in plane {i + 1}{j + 1}", {}
        if not _eqmat(mmul(M.C1(vR), Sn), mscale(mmul(Sn, C0), s2)):
            return "REFUTED", f"C1 is not rotation-equivariant in plane {i + 1}{j + 1}", {}
    return "CERTIFIED", ("P, L and C1 are equivariant under rotations of xi in the stated planes (any real "
                         "t = tan(theta/2)), with Shat = R (x) S invertible; hence A(R xi) is similar to A(xi)"), {}


def _model_t(c):
    o = c["objects"]
    md = o.get("model")
    if o.get("mode") != "general_t" or not isinstance(md, dict):
        raise G5Error("ERROR", "objects.mode must be general_t")
    names = c.get("variables", {}).get("names") if isinstance(c.get("variables"), dict) else None
    if names != G.GENERAL_T_VARS:
        raise G5Error("ERROR", f"variables.names must be {G.GENERAL_T_VARS}")
    return G.model("general_t", _F(md["b1"]), _F(md["b2"])), G.GENERAL_T_VARS


HANDLERS = {
    "g5_clifford": h_g5_clifford,
    "g5_LLdag": h_g5_LLdag,
    "g5_reduction": h_g5_reduction,
    "g5_detS0": h_g5_detS0,
    "g5_detS0_box": h_g5_detS0_box,
    "g5_ray_chart": h_g5_ray_chart,
    "g5_restricted": h_g5_restricted,
    "g5_R8": h_g5_R8,
    "g5_dispersion": h_g5_dispersion,
    "g5_frozen_consistency": h_g5_frozen_consistency,
    "g5_frozen_matrix": h_g5_frozen_matrix,
    "g5_general_charts": h_g5_general_charts,
    "g5_ray_chart2": h_g5_ray_chart2,
    "g5_rotation": h_g5_rotation,
}

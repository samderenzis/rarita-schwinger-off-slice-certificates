"""B0 proof-bearing checker (standard library only).  Claim types:

  g5_explicit_chain     (B42)  H12 chain v -> w at a registered point (pre-registration v2 5.2; Addendum 1)
  g5_structure_b0       (B43)  ranks of B^j, B = d0 (P - r), j = 1..3; multiplicity; P(ker L) in ker L; Prop. 5.1(b)
  g5_detS0_point        (B44)  H3: d0 = det S^0 != 0 at the selected root
  g5_structure_piprime  (B45)  the same chain at pi' in {0, 1/3, 1/2, 1} (pi'-invariance, Prop. 5.1(a))

Fixed stage order (package v5 section 6, v5 Amendment 1 stage 9a); each reason starts with the tag of the first
failing stage, and details["b0_stages"] records every evaluated stage:
  [SCHEMA] [ISOLATION] [FACTOR-DIV] [FACTOR-ROOT] [FACTOR-IRRED] [BINDING] [CONVENTION] [R] [M-CONST]
  [CHAIN-b] [CHAIN-c] [NONZERO-d0] [NONZERO-v] [STRUCTURE] [SCOPE]

Convention (Addendum 1, approved 2026-11-28): Bnum := d0 P = Minv Bnum_code, Bnum_code = d0 M P (the frozen
model's Bnum).  The controlling chain equations are, modulo p,
    Bnum v - r d0 v = 0,     Bnum w - r d0 w = d0 v,
and the M-form  Bnum_code v - r d0 M v = 0,  Bnum_code w - r d0 M w = d0 M v  is a supplementary consistency check.
P, L, S, M, Minv are never taken from a certificate: they are rebuilt here (Minv, if supplied, is compared).
No element of Q(i)[theta]/(p) is ever inverted (R1); nonzero claims are certified by interval enclosures.
"""
from fractions import Fraction

from gen43_trackb import canon
from gen43_trackb.mv import g5 as G
from gen43_trackb.mv import poly as UP
from gen43_trackb.mv.gpoly import GPoly, const_det, const_inverse, const_mul

from . import B0_CHECKER_VERSION
from . import qitheta as QT
from .qitheta import B0Error
from .register import B0_CONTEXT

ONE, ZQ = (Fraction(1), Fraction(0)), (Fraction(0), Fraction(0))
I1, MI1 = (Fraction(0), Fraction(1)), (Fraction(0), Fraction(-1))
M1 = (Fraction(-1), Fraction(0))

# ---------------------------------------------------------------- registered constants
# T0: the registered Gamma representation, written out entry by entry (package v5 9.A; Amendment 1 T0).
# Rows top to bottom, entries left to right; "i" = imaginary unit.
_T0_TEXT = {
    0: "i 0 0 0 ; 0 i 0 0 ; 0 0 -i 0 ; 0 0 0 -i",
    1: "0 0 0 1 ; 0 0 1 0 ; 0 1 0 0 ; 1 0 0 0",
    2: "0 0 0 -i ; 0 0 i 0 ; 0 -i 0 0 ; i 0 0 0",
    3: "0 0 1 0 ; 0 0 0 -1 ; 1 0 0 0 ; 0 -1 0 0",
    4: "0 0 -i 0 ; 0 0 0 -i ; i 0 0 0 ; 0 i 0 0",
}
_ENTRY = {"0": ZQ, "1": ONE, "-1": M1, "i": I1, "-i": MI1}
REGISTERED_GAMMA = {a: [[_ENTRY[x] for x in row.split()] for row in txt.split(";")] for a, txt in _T0_TEXT.items()}
REGISTERED_DET_M = (Fraction(81), Fraction(0))

REGISTERED_MODEL = {"b1": "1", "b2": "1/3", "m2": "823/142944"}
REGISTERED_W = "823/47648"
REGISTERED_TAUS = ("11/100", "9/100", "1/20", "1/10")          # pre-registration v2 section 3
K_REF = ("20/99", "0", "3", "0")                               # pre-registration v2 section 4 / C2
XI_REF = ("20/99", "0", "1", "0")
TAU_REF = "1/10"
DEP_FIXED = ("G5-B03-reduction-LP-C1L", "G5-B09-dispersion", "G5-B15-parity")
B36_TYPE = "g5_point_spectrum_theta"
MAX_REFINE_CAP = 400


class _Trace:
    def __init__(self):
        self.stages = []

    def ok(self, tag):
        self.stages.append([tag, "PASS"])

    def fail(self, verdict, tag, reason):
        self.stages.append([tag, "FAIL"])
        raise B0Error(verdict, tag, reason)


def _q(s):
    return QT.q_from_str(s)


def _need(o, key, typ=None):
    if key not in o:
        raise B0Error("ERROR", "[SCHEMA]", f"missing field {key}")
    v = o[key]
    if typ is not None and not isinstance(v, typ):
        raise B0Error("ERROR", "[SCHEMA]", f"field {key} has the wrong type")
    return v


# ---------------------------------------------------------------- [M-CONST] (computed once; constant matrices)
def _cm(A, B):
    return const_mul(A, B)


def _neg(A):
    return [[(-x[0], -x[1]) for x in r] for r in A]


def _eye(n):
    return [[ONE if i == j else ZQ for j in range(n)] for i in range(n)]


def _paper_M(gam):
    """M_paper: block (i, k), i, k = 1..4, is Gamma^{0ik} = Gamma^0 Gamma^i Gamma^k for i != k, else 0."""
    M = [[ZQ] * 16 for _ in range(16)]
    for i in range(1, 5):
        for k in range(1, 5):
            if i == k:
                continue
            blk = _cm(_cm(gam[0], gam[i]), gam[k])
            for a in range(4):
                for b in range(4):
                    M[4 * (i - 1) + a][4 * (k - 1) + b] = blk[a][b]
    return M


def _frozen_Mmat(gam):
    """Transcription of the frozen rs_model.py line-74 rule: block (i, k) = g3(i, 0, k) = Gamma^{i0k}
    (= Gamma^i Gamma^0 Gamma^k for i != k, else 0).  Frozen code is not executed."""
    M = [[ZQ] * 16 for _ in range(16)]
    for i in range(1, 5):
        for k in range(1, 5):
            if i == k:
                continue
            blk = _cm(_cm(gam[i], gam[0]), gam[k])
            for a in range(4):
                for b in range(4):
                    M[4 * (i - 1) + a][4 * (k - 1) + b] = blk[a][b]
    return M


_MCONST = {}


def m_const():
    """Returns (M, Minv) after the [M-CONST] checks (0), (a)-(e); raises B0Error REFUTED on any failure."""
    if "ok" in _MCONST:
        return _MCONST["ok"]
    gam = G.GAMMA
    # (0) representation binding: the model's Gamma equal the registered matrices entry by entry
    for a in range(5):
        if [list(map(tuple, r)) for r in gam[a]] != [list(map(tuple, r)) for r in REGISTERED_GAMMA[a]]:
            raise B0Error("REFUTED", "[M-CONST]", f"(0) Gamma^{a} differs from the registered matrix")
    M = G.MM_const()
    # (a) M equals the Gamma^{0ik} construction from the registered matrices
    if M != _paper_M(REGISTERED_GAMMA):
        raise B0Error("REFUTED", "[M-CONST]", "(a) M differs from the Gamma^{0ik} construction")
    # (b) M = -Mmat_frozen (and M != Mmat_frozen)
    Mmat = _frozen_Mmat(REGISTERED_GAMMA)
    if M != _neg(Mmat) or M == Mmat:
        raise B0Error("REFUTED", "[M-CONST]", "(b) M is not -Mmat of the frozen rs_model.py")
    Minv = const_inverse(M)
    # (c), (d) both inverse identities
    if _cm(M, Minv) != _eye(16):
        raise B0Error("REFUTED", "[M-CONST]", "(c) M Minv != I")
    if _cm(Minv, M) != _eye(16):
        raise B0Error("REFUTED", "[M-CONST]", "(d) Minv M != I")
    # (e) determinant (does not fix the sign: det(-M) = det M)
    if const_det(M) != REGISTERED_DET_M:
        raise B0Error("REFUTED", "[M-CONST]", "(e) det M != 81")
    _MCONST["ok"] = (M, Minv)
    return M, Minv


# ---------------------------------------------------------------- objects at a point
_PT = {}


def point_objects(model, xi, w, pip):
    """Elements of Q(i)[theta] (unreduced): Bnum_code (16x16), L (4x16), C1 (4x4), d0, rebuilt from the frozen
    stdlib model (gen43_trackb/mv/g5.py) at covector xi, mu^2 = w, pi' = pip."""
    key = (tuple(model.items()), tuple(xi), w, pip)
    if key in _PT:
        return _PT[key]
    Mo = G.model("ray", _q(model["b1"]), _q(model["b2"]), _q(model["m2"]))
    n = Mo.n
    cov = [GPoly.const(n, x) for x in xi]
    conv = lambda M_: [[QT.to_theta(Mo.to_ray(e), w, pip) for e in row] for row in M_]
    Bc = conv(Mo.Bnum(cov))
    Lm = conv(Mo.L(cov))
    C1 = conv(Mo.C1(cov))
    d0 = QT.to_theta(Mo.to_ray(Mo.d0_base), w, pip)
    _PT[key] = (Bc, Lm, C1, d0)
    return _PT[key]


def bnum_from_code(Minv, Bc, p):
    """Bnum = Minv * Bnum_code, reduced modulo p (Minv constant)."""
    out = []
    for i in range(16):
        row = []
        for j in range(16):
            s = QT.ZERO
            for k in range(16):
                c = Minv[i][k]
                if c == ZQ or QT.zis_zero(Bc[k][j]):
                    continue
                s = QT.zadd(s, QT.zscale_q(Bc[k][j], c))
            row.append(QT.zred(s, p))
        out.append(row)
    return out


def const_mat_elems(A):
    return [[QT.zconst(x) for x in row] for row in A]


# ---------------------------------------------------------------- shared stages
def _parse_common(c, T):
    o = _need(c, "objects", dict)
    scope = _need(o, "scope", str)
    model = _need(o, "model", dict)
    for k in ("b1", "b2", "m2"):
        _q(_need(model, k, str))
    point = _need(o, "point", dict)
    tau, w = _q(_need(point, "tau", str)), _q(_need(point, "w", str))
    pip = _q(point["pip"]) if "pip" in point else None
    th = _need(o, "theta", dict)
    p = QT.qpoly_from_json(_need(th, "p", list))
    iv = _need(th, "interval", list)
    if len(iv) != 2:
        raise B0Error("ERROR", "[SCHEMA]", "interval must be [lo, hi]")
    lo, hi = _q(iv[0]), _q(iv[1])
    if not lo < hi:
        raise B0Error("ERROR", "[SCHEMA]", "interval must have lo < hi")
    f = QT.qpoly_from_json(_need(th, "f_theta", list))
    mr = _need(th, "max_refine", int)
    if not 0 <= mr <= MAX_REFINE_CAP:
        raise B0Error("ERROR", "[SCHEMA]", "max_refine out of range")
    if UP.deg(p) < 1 or UP.deg(f) < 1:
        raise B0Error("ERROR", "[SCHEMA]", "p and f_theta must have degree >= 1")
    deps = _need(c, "depends_on", list)
    dh = _need(o, "dependency_hashes", dict)
    T.ok("[SCHEMA]")
    return dict(o=o, scope=scope, model=model, point=point, tau=tau, w=w, pip=pip, p=p, lo=lo, hi=hi, f=f, mr=mr,
                deps=deps, dh=dh)


def _isolation(P, T):
    p, lo, hi = P["p"], P["lo"], P["hi"]
    try:
        cnt = QT.count_roots_closed(p, lo, hi)
    except ValueError:
        T.fail("INCONCLUSIVE", "[ISOLATION]", "an interval endpoint is a root of p")
    if cnt != 1:
        T.fail("INCONCLUSIVE", "[ISOLATION]", f"interval contains {cnt} roots of p, not exactly 1")
    T.ok("[ISOLATION]")


def _factor(P, T):
    p, f, lo, hi = P["p"], P["f"], P["lo"], P["hi"]
    if not QT.divides(f, p):
        T.fail("REFUTED", "[FACTOR-DIV]", "claimed f_theta does not divide p")
    T.ok("[FACTOR-DIV]")
    sl, sh = UP.ev(f, lo), UP.ev(f, hi)
    if not (sl * sh < 0):
        T.fail("REFUTED", "[FACTOR-ROOT]", "claimed f_theta has no sign change on the interval")
    cof, _ = UP.divmod_(p, f)
    if UP.deg(cof) >= 1:
        if UP.ev(cof, lo) == 0 or UP.ev(cof, hi) == 0 or QT.count_roots_closed(cof, lo, hi) != 0:
            T.fail("REFUTED", "[FACTOR-ROOT]", "the cofactor p / f_theta has a root in the interval")
    T.ok("[FACTOR-ROOT]")
    irr = QT.irreducible_over_q(f)
    if irr is False:
        T.fail("REFUTED", "[FACTOR-IRRED]", "claimed f_theta is reducible over Q (R2)")
    if irr is None:
        T.fail("INCONCLUSIVE", "[FACTOR-IRRED]", "irreducibility test not implemented for this degree/shape")
    T.ok("[FACTOR-IRRED]")


def _binding(c, P, T, pip_from_id=None):
    batch = B0_CONTEXT.get("batch")
    tau_s = QT.q_to_str(P["tau"])
    if tau_s not in REGISTERED_TAUS:
        T.fail("INCONCLUSIVE", "[BINDING]", f"tau = {tau_s} is not a registered B0 point")
    if P["model"] != REGISTERED_MODEL or QT.q_to_str(P["w"]) != REGISTERED_W:
        T.fail("INCONCLUSIVE", "[BINDING]", "model or w differs from the registered values")
    if batch is None:
        T.fail("INCONCLUSIVE", "[BINDING]", "dependency contents not supplied (B0_CONTEXT not set)")
    b36 = [d for d in P["deps"] if isinstance(d, str) and d.startswith("G5-B36-")]
    if len(b36) != 1:
        T.fail("INCONCLUSIVE", "[BINDING]", "depends_on must name exactly one B36 certificate")
    need = [b36[0]] + list(DEP_FIXED)
    for d in need:
        if d not in P["deps"]:
            T.fail("INCONCLUSIVE", "[BINDING]", f"depends_on lacks {d}")
        dc = batch.get(d)
        if dc is None:
            T.fail("INCONCLUSIVE", "[BINDING]", f"dependency {d} is not in the batch")
        want = P["dh"].get(d)
        got = canon.sha256_bytes(canon.to_bytes(dc))
        if want != got:
            T.fail("INCONCLUSIVE", "[BINDING]", f"dependency hash mismatch for {d}")
    b = batch[b36[0]]
    if b.get("claim_type") != B36_TYPE:
        T.fail("INCONCLUSIVE", "[BINDING]", "the named B36 dependency has the wrong claim type")
    bo = b.get("objects", {})
    bt = bo.get("theta", {})
    if bo.get("point", {}).get("tau") != tau_s or bo.get("point", {}).get("w") != QT.q_to_str(P["w"]):
        T.fail("INCONCLUSIVE", "[BINDING]", "tau or w differs from the bound B36 certificate")
    if bo.get("model") != P["model"]:
        T.fail("INCONCLUSIVE", "[BINDING]", "model differs from the bound B36 certificate")
    if bt.get("p") != QT.qpoly_to_json(P["p"]) or bt.get("interval") != [QT.q_to_str(P["lo"]), QT.q_to_str(P["hi"])]:
        T.fail("INCONCLUSIVE", "[BINDING]", "p or the isolating interval differs from the bound B36 certificate")
    if pip_from_id is not None and (P["pip"] is None or QT.q_to_str(P["pip"]) != pip_from_id):
        T.fail("INCONCLUSIVE", "[BINDING]", "pi' in the claim_id differs from objects.point.pip")
    T.ok("[BINDING]")


def _convention(P, T):
    o = P["o"]
    cv = _need(o, "covector", dict)
    k = [_q(x) for x in _need(cv, "k", list)]
    xi = [_q(x) for x in _need(cv, "xi", list)]
    if len(k) != 4 or len(xi) != 4:
        T.fail("ERROR", "[SCHEMA]", "k and xi must have 4 entries")
    b1, b2 = _q(P["model"]["b1"]), _q(P["model"]["b2"])
    E = (b1, b1, b2, b2)                         # E(y0) = diag(b1, b1/sin, b2, b2/sin) at y0 (sin = 1)
    # (i) k = E(y0)^{-T} xi, i.e. k_j = xi_j * (1 / E_jj)   (k3 = 3 xi3 at the witness)
    for j in range(4):
        if k[j] != xi[j] * (1 / E[j]):
            T.fail("REFUTED", "[CONVENTION]", "(i) xi != E(y0)^T k")
    t = P["tau"]
    if xi != [2 * t, Fraction(0), 1 - t * t, Fraction(0)]:
        T.fail("REFUTED", "[CONVENTION]", "(ii) xi != xi'(tau) = (2 tau, 0, 1 - tau^2, 0)")
    kr = [_need(cv, "k_ref", list), _need(cv, "xi_ref", list), _need(cv, "tau_ref", str)]
    if tuple(kr[0]) != K_REF or tuple(kr[1]) != XI_REF or kr[2] != TAU_REF:
        T.fail("REFUTED", "[CONVENTION]", "(iii) reference covector differs from k* = (20/99,0,3,0), xi* = (20/99,0,1,0)")
    kref = [_q(x) for x in K_REF]
    xref = [_q(x) for x in XI_REF]
    tr = _q(TAU_REF)
    if [kref[j] * E[j] for j in range(4)] != xref or \
            [x * Fraction(100, 99) for x in (2 * tr, Fraction(0), 1 - tr * tr, Fraction(0))] != xref:
        T.fail("REFUTED", "[CONVENTION]", "(iii) reference identities xi* = E^T k* = xi'(1/10) * 100/99 fail")
    T.ok("[CONVENTION]")
    return xi


def _r(P, T):
    r = _q(_need(P["o"], "r", str))
    if r != 1 + P["tau"] ** 2:
        T.fail("REFUTED", "[R]", "r != 1 + tau^2")
    T.ok("[R]")
    return r


def _mconst(P, T):
    try:
        M, Minv = m_const()
    except B0Error as e:
        T.fail(e.verdict, e.tag, e.reason)
    o = P["o"]
    if "Minv" in o:
        sup = o["Minv"]
        if not (isinstance(sup, list) and len(sup) == 16):
            T.fail("ERROR", "[SCHEMA]", "Minv must be 16 x 16")
        mine = [[[QT.q_to_str(x[0]), QT.q_to_str(x[1])] for x in row] for row in Minv]
        if sup != mine:
            T.fail("REFUTED", "[M-CONST]", "certificate-supplied Minv differs from the checker's exact inverse")
    T.ok("[M-CONST]")
    return M, Minv


def _scope(P, T):
    if P["scope"] != "POINTWISE":
        T.fail("INCONCLUSIVE", "[SCOPE]", "B0 certifies POINTWISE claims only")
    T.ok("[SCOPE]")


def _root(P, sub=None):
    lo, hi = (P["lo"], P["hi"]) if sub is None else sub
    return QT.Root(P["f"], lo, hi)


def _nonzero_proof(P, key, T, tag):
    """Optional objects.nonzero_proofs[key] = {"interval": [lo, hi], "max_refine": n}: a sub-interval of I."""
    np_ = P["o"].get("nonzero_proofs", {})
    spec = np_.get(key) if isinstance(np_, dict) else None
    if spec is None:
        return _root(P), P["mr"]
    try:
        lo, hi = _q(spec["interval"][0]), _q(spec["interval"][1])
        mr = int(spec.get("max_refine", P["mr"]))
    except (KeyError, IndexError, TypeError, ValueError):
        T.fail("ERROR", "[SCHEMA]", f"bad nonzero_proofs.{key}")
    if not (P["lo"] <= lo < hi <= P["hi"]) or not 0 <= mr <= MAX_REFINE_CAP:
        T.fail("ERROR", "[SCHEMA]", f"nonzero_proofs.{key} interval must lie inside the isolating interval")
    try:
        return _root(P, (lo, hi)), mr
    except ValueError:
        T.fail("INCONCLUSIVE", tag, f"nonzero_proofs.{key} interval does not bracket the root")


def _nonzero_d0(P, d0, T):
    root, mr = _nonzero_proof(P, "d0", T, "[NONZERO-d0]")
    res, k = QT.certify_nonzero(d0, P["f"], root, mr)
    if res == "ZERO":
        T.fail("REFUTED", "[NONZERO-d0]", "d0 == 0 at theta* (exact)")
    if res == "UNDECIDED":
        T.fail("INCONCLUSIVE", "[NONZERO-d0]", f"d0 enclosure contains 0 after {k} refinements")
    T.ok("[NONZERO-d0]")
    return k


# ---------------------------------------------------------------- chain (B42, B45)
def _chain(c, P, T, pip):
    o = P["o"]
    p, f = P["p"], P["f"]
    dp = UP.deg(p)
    xi = _convention(P, T)
    r = _r(P, T)
    M, Minv = _mconst(P, T)
    try:
        v = QT.vec_from_json(_need(o, "v", list), 16, dp)
        wv = QT.vec_from_json(_need(o, "w", list), 16, dp)
        j = _need(o, "nonzero_v_index", int)
    except B0Error as e:
        T.fail(e.verdict, e.tag, e.reason)
    if not 0 <= j < 16:
        T.fail("ERROR", "[SCHEMA]", "nonzero_v_index out of range")
    Bc, Lm, C1, d0 = point_objects(P["model"], xi, P["w"], pip)
    # [CHAIN-b]  L v = 0 and L w = 0 modulo p, every one of the 4 entries
    for name, vec in (("v", v), ("w", wv)):
        Lx = QT.mat_vec(Lm, vec, p)
        for i, e in enumerate(Lx):
            if not QT.zis_zero(e):
                T.fail("REFUTED", "[CHAIN-b]", f"L {name} != 0 modulo p (entry {i})")
    T.ok("[CHAIN-b]")
    # [CHAIN-c]  controlling (Addendum 1 section 4) and M-form (section 5)
    Bn = bnum_from_code(Minv, Bc, p)
    rd0 = QT.zscale_q(d0, (r, Fraction(0)))
    lhs1 = QT.vec_sub(QT.mat_vec(Bn, v, p), QT.vec_scale(v, rd0, p))
    if not QT.vec_is_zero_mod(lhs1, p):
        T.fail("REFUTED", "[CHAIN-c]", "Bnum v - r d0 v != 0 modulo p")
    lhs2 = QT.vec_sub(QT.vec_sub(QT.mat_vec(Bn, wv, p), QT.vec_scale(wv, rd0, p)), QT.vec_scale(v, d0, p))
    if not QT.vec_is_zero_mod(lhs2, p):
        T.fail("REFUTED", "[CHAIN-c]", "Bnum w - r d0 w != d0 v modulo p")
    Mz = const_mat_elems(M)
    Mv, Mw = QT.mat_vec(Mz, v, p), QT.mat_vec(Mz, wv, p)
    m1 = QT.vec_sub(QT.mat_vec(Bc, v, p), QT.vec_scale(Mv, rd0, p))
    m2 = QT.vec_sub(QT.vec_sub(QT.mat_vec(Bc, wv, p), QT.vec_scale(Mw, rd0, p)), QT.vec_scale(Mv, d0, p))
    if not (QT.vec_is_zero_mod(m1, p) and QT.vec_is_zero_mod(m2, p)):
        T.fail("REFUTED", "[CHAIN-c]", "M-form consistency check fails")
    T.ok("[CHAIN-c]")
    k0 = _nonzero_d0(P, d0, T)
    # [NONZERO-v]
    if all(QT.zero_mod(x, f) for x in v):
        T.fail("REFUTED", "[NONZERO-v]", "v == 0 at theta* (every entry is 0 modulo f_theta)")
    root, mr = _nonzero_proof(P, "v", T, "[NONZERO-v]")
    res, k1 = QT.certify_nonzero(v[j], f, root, mr)
    if res == "ZERO":
        T.fail("REFUTED", "[NONZERO-v]", f"v[{j}] == 0 at theta*")
    if res == "UNDECIDED":
        T.fail("INCONCLUSIVE", "[NONZERO-v]", f"v[{j}] enclosure contains 0 after {k1} refinements")
    T.ok("[NONZERO-v]")
    return {"refinements_d0": k0, "refinements_v": k1}


def _finish(T, extra=None):
    d = {"b0_stages": T.stages, "b0_checker_version": B0_CHECKER_VERSION}
    if extra:
        d.update(extra)
    return d


def _run(handler_body, c):
    T = _Trace()
    try:
        extra, reason = handler_body(c, T)
        return "CERTIFIED", reason, _finish(T, extra)
    except B0Error as e:
        if not T.stages or T.stages[-1] != [e.tag, "FAIL"]:
            T.stages.append([e.tag, "FAIL"])
        return e.verdict, f"{e.tag} {e.reason}", _finish(T)


def _body_chain(c, T):
    P = _parse_common(c, T)
    if P["pip"] is None:
        T.fail("ERROR", "[SCHEMA]", "point.pip is required")
    _isolation(P, T)
    _factor(P, T)
    _binding(c, P, T)
    extra = _chain(c, P, T, P["pip"])
    _scope(P, T)
    return extra, (f"explicit chain v -> w certified at tau = {QT.q_to_str(P['tau'])}, pi' = {QT.q_to_str(P['pip'])}: "
                   "L v = L w = 0, Bnum v = r d0 v, Bnum w = r d0 w + d0 v (mod p; Bnum = d0 P = Minv Bnum_code), "
                   "M-form consistent, d0 != 0 and v != 0 at theta*")


def _pip_from_claim_id(cid):
    # G5-B45-structure-piprime-<v>-tau=<t>, <v> written with "_" for "/"
    try:
        part = cid.split("-piprime-")[1].split("-tau=")[0]
    except (AttributeError, IndexError):
        return None
    return part.replace("_", "/")


def _body_piprime(c, T):
    P = _parse_common(c, T)
    if P["pip"] is None:
        T.fail("ERROR", "[SCHEMA]", "point.pip is required")
    _isolation(P, T)
    _factor(P, T)
    _binding(c, P, T, pip_from_id=_pip_from_claim_id(c.get("claim_id")))
    extra = _chain(c, P, T, P["pip"])
    _scope(P, T)
    extra["multiplicity_report"] = "report only (not certified): see objects.multiplicity_report"
    return extra, (f"pi'-invariance: the same chain holds at pi' = {QT.q_to_str(P['pip'])}, tau = "
                   f"{QT.q_to_str(P['tau'])}")


def _body_detS0(c, T):
    P = _parse_common(c, T)
    _isolation(P, T)
    _factor(P, T)
    _binding(c, P, T)
    try:
        claimed = QT.elem_from_json(_need(P["o"], "d0", list), UP.deg(P["p"]))
    except B0Error as e:
        T.fail(e.verdict, e.tag, e.reason)
    Mo = G.model("ray", _q(P["model"]["b1"]), _q(P["model"]["b2"]), _q(P["model"]["m2"]))
    d0 = QT.zred(QT.to_theta(Mo.to_ray(Mo.d0_base), P["w"]), P["p"])
    if claimed != d0:
        T.fail("REFUTED", "[NONZERO-d0]", "claimed d0 differs from det S^0 rebuilt from the model (mod p)")
    k = _nonzero_d0(P, d0, T)
    _scope(P, T)
    return {"refinements_d0": k}, f"H3: d0 = det S^0 != 0 at theta*, tau = {QT.q_to_str(P['tau'])}"


# ---------------------------------------------------------------- structure (B43)
def _rank_cert(A, cert, f, P, T, label):
    """Exact rank of A (n x m elements, reduced mod f) from a nonzero minor (lower bound, interval) and
    m - rho independent kernel vectors (upper bound).  Returns rho."""
    n, m = len(A), len(A[0])
    try:
        rho = int(cert["rank"])
        R, C = cert["rows"], cert["cols"]
        Kv = [QT.vec_from_json(x, m, UP.deg(f)) for x in cert["kernel"]]
        KR, KC = cert["kernel_minor"]["rows"], cert["kernel_minor"]["cols"]
    except (KeyError, TypeError, ValueError):
        T.fail("ERROR", "[SCHEMA]", f"{label}: malformed rank certificate")
    except B0Error as e:
        T.fail(e.verdict, e.tag, e.reason)
    if not (0 <= rho <= min(n, m)) or len(R) != rho or len(C) != rho or len(Kv) != m - rho:
        T.fail("ERROR", "[SCHEMA]", f"{label}: inconsistent sizes")
    if sorted(set(R)) != list(R) or sorted(set(C)) != list(C) or any(not 0 <= x < n for x in R) \
            or any(not 0 <= x < m for x in C):
        T.fail("ERROR", "[SCHEMA]", f"{label}: bad index sets")
    if rho:
        res, _ = QT.det_nonzero([[A[i][j] for j in C] for i in R], f, _root(P), P["mr"])
        if res != "NONZERO":
            T.fail("INCONCLUSIVE", "[STRUCTURE]", f"{label}: rank minor not certified nonzero")
    for kv in Kv:
        if not QT.vec_is_zero_mod(QT.mat_vec(A, kv, f), f):
            T.fail("REFUTED", "[STRUCTURE]", f"{label}: a claimed kernel vector is not in the kernel")
    if m - rho:
        q = m - rho
        if len(KR) != q or len(KC) != q or sorted(set(KR)) != list(KR) or list(KC) != list(range(q)):
            T.fail("ERROR", "[SCHEMA]", f"{label}: bad kernel minor")
        res, _ = QT.det_nonzero([[Kv[c][i] for c in range(q)] for i in KR], f, _root(P), P["mr"])
        if res != "NONZERO":
            T.fail("INCONCLUSIVE", "[STRUCTURE]", f"{label}: kernel vectors not certified independent")
    return rho


def _body_structure(c, T):
    P = _parse_common(c, T)
    if P["pip"] is None or P["pip"] != Fraction(1, 2):
        T.fail("ERROR", "[SCHEMA]", "B43 is stated at pi' = 1/2")
    _isolation(P, T)
    _factor(P, T)
    _binding(c, P, T)
    xi = _convention(P, T)
    r = _r(P, T)
    M, Minv = _mconst(P, T)
    o, p, f = P["o"], P["p"], P["f"]
    Bc, Lm, C1, d0 = point_objects(P["model"], xi, P["w"], P["pip"])
    k0 = _nonzero_d0(P, d0, T)
    Bn = bnum_from_code(Minv, Bc, p)
    rd0 = QT.zscale_q(d0, (r, Fraction(0)))
    B = [[QT.zred(QT.zsub(Bn[i][j], rd0) if i == j else Bn[i][j], f) for j in range(16)] for i in range(16)]
    certs = _need(o, "rank_certificates", list)
    by_j = {}
    for rc in certs:
        if isinstance(rc, dict) and rc.get("j") in (1, 2, 3):
            by_j[rc["j"]] = rc
    claimed = _need(o, "claimed_dims", list)
    if sorted(by_j) != [1, 2, 3] or len(claimed) != 3:
        T.fail("INCONCLUSIVE", "[STRUCTURE]", "rank certificates for B, B^2, B^3 are required (stabilisation)")
    Bj = B
    ranks = []
    for jj in (1, 2, 3):
        if jj > 1:
            Bj = QT.mat_mul(Bj, B, f)
        ranks.append(_rank_cert(Bj, by_j[jj], f, P, T, f"B^{jj}"))
    dims = [16 - x for x in ranks]
    if dims != [int(x) for x in claimed]:
        T.fail("REFUTED", "[STRUCTURE]", f"kernel dimensions {dims} differ from the claimed {claimed}")
    if ranks[1] != ranks[2]:
        T.fail("INCONCLUSIVE", "[STRUCTURE]", "ker B^2 != ker B^3: stabilisation not reached by j = 3")
    mult = dims[1]
    if int(_need(o, "claimed_multiplicity", int)) != mult:
        T.fail("REFUTED", "[STRUCTURE]", f"algebraic multiplicity is {mult}, not the claimed value")
    # Prop. 5.1(b) as a full matrix identity: L Bnum = d0 C1 L (mod p)
    LB = QT.mat_mul(Lm, Bn, p)
    C1L = QT.mat_scale(QT.mat_mul(C1, Lm, p), d0, p)
    if any(not QT.zero_mod(QT.zsub(a, b), p) for ra, rb in zip(LB, C1L) for a, b in zip(ra, rb)):
        T.fail("REFUTED", "[STRUCTURE]", "L Bnum != d0 C1 L (Prop. 5.1(b))")
    # rank L = 4 and P(ker L) in ker L via a 12-vector basis of ker L
    Lc = [[QT.zred(e, f) for e in row] for row in Lm]
    rhoL = _rank_cert(Lc, _need(o, "L_rank_certificate", dict), f, P, T, "L")
    if rhoL != 4:
        T.fail("REFUTED", "[STRUCTURE]", f"rank L = {rhoL}, not 4")
    # the 12 kernel vectors of the L rank certificate are a certified basis of ker L; check L Bnum n = 0
    for kv in _need(o, "L_rank_certificate", dict)["kernel"]:
        vec = QT.vec_from_json(kv, 16, UP.deg(f))
        if not QT.vec_is_zero_mod(QT.mat_vec(Lm, QT.mat_vec(Bn, vec, p), p), p):
            T.fail("REFUTED", "[STRUCTURE]", "P(ker L) is not contained in ker L")
    T.ok("[STRUCTURE]")
    _scope(P, T)
    return ({"refinements_d0": k0, "ranks": ranks, "dims": dims, "multiplicity": mult},
            f"structure at tau = {QT.q_to_str(P['tau'])}, pi' = 1/2: dims ker B^j = {dims}, multiplicity {mult}, "
            "L Bnum = d0 C1 L, rank L = 4, P(ker L) in ker L")


def h_explicit_chain(c, rep):
    return _run(_body_chain, c)


def h_structure_b0(c, rep):
    return _run(_body_structure, c)


def h_detS0_point(c, rep):
    return _run(_body_detS0, c)


def h_structure_piprime(c, rep):
    return _run(_body_piprime, c)


HANDLERS_B0 = {
    "g5_explicit_chain": h_explicit_chain,
    "g5_structure_b0": h_structure_b0,
    "g5_detS0_point": h_detS0_point,
    "g5_structure_piprime": h_structure_piprime,
}

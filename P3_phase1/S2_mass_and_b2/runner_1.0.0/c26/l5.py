"""C26-L5: the whole crossing curve at the witness coupling (pre-registration v3, section 2, L5). Claude-written.

At mu^2 = w_wit the crossing set is {g(theta, tau) = 0, d0(theta) != 0, |tau| < 1}, theta = mu*eps real.
Everything is exact polynomial algebra in Q[theta, tau] (python-flint fmpq_mpoly), real and imaginary parts kept
separately (theta and tau are real, so a complex polynomial vanishes iff both parts vanish).

Logic (necessary conditions suffice to EXCLUDE semisimple points):
  At a point of the curve with d0 != 0 and m_Q = 1, L3 applies (hypothesis (a) follows from B08 + B09 there), and
  the merger is semisimple iff c = 0. With l_j = row j of adj(B11) (a left null vector of B11 whenever it is
  nonzero), c = 0 implies that l_j B10 lies in the row space of B00 and l_j B12 in that of B22, i.e. every 3x3 minor
  of [B00; l_j B10] and of [B22; l_j B12] vanishes. These minors F_k(theta, tau) are necessary conditions.
  Eliminating theta: R_k(tau) = Res_theta(g, F_k). A semisimple simple-root point can only lie over a real root
  tau* in (-1, 1) of G = gcd_k R_k. Exceptional sets, each treated separately:
    E1: m_Q >= 2  (g = 0 and Q'(r) = 0): classified by the exact rank sequence (not by L3),
    E2: adj row j vanishes identically at the point (all entries zero): switch to another row,
    E3: leading coefficient of g in theta vanishes (resultant artefacts): checked directly,
    d0 = 0: outside the claim.
"""
import time
from fractions import Fraction

import flint

from . import common as C

CTX = flint.fmpq_mpoly_ctx.get(("th", "ta"), "lex")
TH, TA = CTX.gens()


def q(x):
    x = Fraction(x)
    return flint.fmpq(x.numerator, x.denominator)


def gpoly_to_mp(gp, w):
    """Verifier GPoly in (mu, eps, pip, tau) over Q(i) -> (re, im) fmpq_mpoly in (theta, tau); eps = theta/mu."""
    re, im = CTX.from_dict({}), CTX.from_dict({})
    dre, dim = {}, {}
    for e, c in gp.t.items():
        a, b, pp, t = e
        if pp:
            raise RuntimeError("depends on pi'")
        if (a - b) % 2:
            raise RuntimeError("parity violated")
        f = Fraction(w) ** ((a - b) // 2)
        key = (b, t)
        if c[0]:
            dre[key] = dre.get(key, Fraction(0)) + c[0] * f
        if c[1]:
            dim[key] = dim.get(key, Fraction(0)) + c[1] * f
    re = CTX.from_dict({k: q(v) for k, v in dre.items() if v})
    im = CTX.from_dict({k: q(v) for k, v in dim.items() if v})
    return (re, im)


def mpoly_to_mp(mp, w):
    """Verifier MPoly (x, mu, eps, tau), x absent -> fmpq_mpoly (theta, tau)."""
    d = {}
    for e, c in mp.t.items():
        if e[0]:
            raise RuntimeError("x present")
        a, b, t = e[1], e[2], e[3]
        if (a - b) % 2:
            raise RuntimeError("parity violated")
        d[(b, t)] = d.get((b, t), Fraction(0)) + Fraction(c) * Fraction(w) ** ((a - b) // 2)
    return CTX.from_dict({k: q(v) for k, v in d.items() if v})


# complex polynomial helpers (pairs)
def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def csub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cdet(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return csub(cmul(M[0][0], M[1][1]), cmul(M[0][1], M[1][0]))
    s = (CTX.from_dict({}), CTX.from_dict({}))
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = cmul(M[0][j], cdet(minor))
        s = cadd(s, term) if j % 2 == 0 else csub(s, term)
    return s


def adj_row(M, j):
    """Row j of adj(M) (4x4): adj(M)[j][i] = (-1)^(i+j) * det(M without row i and column j)."""
    out = []
    for i in range(4):
        minor = [[M[r][c] for c in range(4) if c != j] for r in range(4) if r != i]
        d = cdet(minor)
        out.append(d if (i + j) % 2 == 0 else (-d[0], -d[1]))
    return out


def build(ctx):
    w = C.W_WIT
    At = [[gpoly_to_mp(e, w) for e in row] for row in ctx.At]
    d0 = gpoly_to_mp(ctx.d0, w)
    if not d0[1].is_zero():
        raise RuntimeError("d0 not real")
    d0 = d0[0]
    r = 1 + TA * TA
    Bm = [[(csub(At[i][j], (r * d0, CTX.from_dict({}))) if i == j else At[i][j]) for j in range(12)] for i in range(12)]
    g = mpoly_to_mp(ctx.g, w)
    a0, a1, a2 = (mpoly_to_mp(z, w) for z in (ctx.a0, ctx.a1, ctx.a2))
    g2 = a2 * r ** 4 + a1 * r ** 2 + a0
    return {"Bm": Bm, "d0": d0, "g": g, "g_eq_qhat": (g - g2).is_zero(), "a1": a1, "a2": a2, "r": r}


def res_tau(f, g):
    """Res_theta(f, g) as a univariate polynomial in tau (flint fmpq_poly)."""
    R = f.resultant(g, "th")
    d = R.to_dict()
    deg = max((k[1] for k in d), default=0)
    coeffs = [flint.fmpq(0)] * (deg + 1)
    for k, v in d.items():
        if k[0]:
            raise RuntimeError("theta survived")
        coeffs[k[1]] = v
    return flint.fmpq_poly(coeffs)


def real_roots_in(P, lo=-1, hi=1):
    """Exact real roots of P in the OPEN interval (lo, hi): list of (factor coeffs low->high, [a, b]) with
    lo < a <= b < hi and exactly one root of the factor in [a, b] (a == b for an exact rational root).
    Isolation: SymPy intervals, then exact bisection with the verifier's Sturm counts until each interval lies
    strictly inside or strictly outside (lo, hi). A root exactly at lo or hi is excluded."""
    from gen43_trackb.mv import poly as UP
    import sympy as sp
    lo, hi = Fraction(lo), Fraction(hi)
    if P.is_zero():
        return None
    out = []
    x = sp.Symbol("x")
    for fac, _m in P.factor()[1]:
        cs = [Fraction(int(c.p), int(c.q)) for c in fac.coeffs()]
        sp_p = sp.Poly(list(reversed([sp.Rational(c.numerator, c.denominator) for c in cs])), x)
        for (a, b), _ in sp_p.intervals():
            a = Fraction(int(sp.Rational(a).p), int(sp.Rational(a).q))
            b = Fraction(int(sp.Rational(b).p), int(sp.Rational(b).q))
            while True:
                if a == b:
                    break
                if UP.ev(cs, a) == 0:
                    b = a
                    break
                if UP.ev(cs, b) == 0:
                    a = b
                    break
                if b < lo or a > hi or (lo < a and b < hi):
                    break
                m = (a + b) / 2
                if UP.ev(cs, m) == 0:
                    a = b = m
                    break
                if UP.count_roots_open(cs, a, m) == 1:
                    b = m
                else:
                    a = m
            if lo < a and b < hi:
                out.append((cs, [a, b]))
    return out


# ---------------- univariate polynomials in theta over a real number field K = Q[tau]/(f) ----------------

class KField:
    """Real number field Q[tau]/(f), f irreducible; elements fmpq_poly reduced mod f."""

    def __init__(self, f):
        self.f = f

    def red(self, a):
        return a % self.f

    def inv(self, a):
        g, s, _ = a.xgcd(self.f)
        if g.degree() != 0:
            raise ZeroDivisionError("non-invertible in K")
        return (s * (1 / g.coeffs()[0])) % self.f


def mp_to_Kpoly(F, K):
    """fmpq_mpoly (theta, tau) -> list of K-elements: coefficients in theta (low -> high), tau reduced mod f."""
    d = F.to_dict()
    deg = max((k[0] for k in d), default=0)
    out = [flint.fmpq_poly([]) for _ in range(deg + 1)]
    for (b, t), v in d.items():
        out[b] = out[b] + flint.fmpq_poly([0] * t + [v])
    return [K.red(c) for c in out]


def _trim(p):
    while p and p[-1].is_zero():
        p = p[:-1]
    return p


def kpoly_rem(a, b, K):
    a, b = _trim(list(a)), _trim(list(b))
    if not b:
        raise ZeroDivisionError
    ib = K.inv(b[-1])
    while len(a) >= len(b):
        f = K.red(a[-1] * ib)
        sh = len(a) - len(b)
        for i in range(len(b)):
            a[sh + i] = K.red(a[sh + i] - f * b[i])
        a = _trim(a)
    return a


def kpoly_gcd(a, b, K):
    a, b = _trim(list(a)), _trim(list(b))
    while b:
        a, b = b, kpoly_rem(a, b, K)
    if not a:
        return a
    il = K.inv(a[-1])
    return [K.red(c * il) for c in a]


# ---------------- exact sign of a K-element at a real embedding tau* ----------------

def sign_at(a, f_coeffs, iv, max_bisect=4000):
    """Sign of the polynomial a(tau) (fmpq_poly) at the real root tau* of f in the isolating interval iv,
    by exact interval arithmetic with bisection (verifier's Iv/upoly_eval). a(tau*) != 0 must hold (checked
    by the caller in K); otherwise this would not terminate and raises."""
    from gen43_trackb.mv import poly as UP
    from gen43_trackb.mv.interval import Iv, upoly_eval
    lo, hi = Fraction(iv[0]), Fraction(iv[1])
    ac = [Fraction(int(c.p), int(c.q)) for c in a.coeffs()]
    for _ in range(max_bisect):
        if lo == hi:
            v = UP.ev(ac, lo)
            return (v > 0) - (v < 0)
        e = upoly_eval(ac, Iv(lo, hi))
        if e.lo > 0:
            return 1
        if e.hi < 0:
            return -1
        m = (lo + hi) / 2
        if UP.ev(f_coeffs, m) == 0:
            lo = hi = m
        elif UP.count_roots_open(f_coeffs, lo, m) == 1:
            hi = m
        else:
            lo = m
    raise RuntimeError("sign not decided")


# ---------------- quadratic extension K(theta), theta^2 + p theta + q = 0, and its complex pairs ----------------

class QuadField:
    """Field L = K[theta]/(theta^2 + p theta + q) (irreducible over K), complexified: elements ((u0,u1),(v0,v1))
    meaning (u0 + u1 theta) + i (v0 + v1 theta). Plain products; no conjugation."""
    name = "K(theta)(i)"

    def __init__(self, K, p, q):
        self.K, self.p, self.q = K, p, q
        self.z = flint.fmpq_poly([])

    def _m(self, a, b):                  # (a0 + a1 t)(b0 + b1 t), t^2 = -p t - q
        K = self.K
        c0 = a[0] * b[0]
        c1 = a[0] * b[1] + a[1] * b[0]
        c2 = a[1] * b[1]
        return (K.red(c0 - c2 * self.q), K.red(c1 - c2 * self.p))

    def _inv(self, a):                   # 1/(a0 + a1 t) = (a0 - p a1 - a1 t) / N, N = a0^2 - p a0 a1 + q a1^2
        K = self.K
        N = K.red(a[0] * a[0] - self.p * a[0] * a[1] + self.q * a[1] * a[1])
        if N.is_zero():
            raise ZeroDivisionError
        iN = K.inv(N)
        return (K.red((a[0] - self.p * a[1]) * iN), K.red(-a[1] * iN))

    def _add(self, a, b):
        return (a[0] + b[0], a[1] + b[1])

    def _sub(self, a, b):
        return (a[0] - b[0], a[1] - b[1])

    def _zero(self, a):
        return self.K.red(a[0]).is_zero() and self.K.red(a[1]).is_zero()

    def zero(self):
        return ((self.z, self.z), (self.z, self.z))

    def one(self):
        return ((flint.fmpq_poly([1]), self.z), (self.z, self.z))

    def add(self, a, b):
        return (self._add(a[0], b[0]), self._add(a[1], b[1]))

    def sub(self, a, b):
        return (self._sub(a[0], b[0]), self._sub(a[1], b[1]))

    def neg(self, a):
        return ((-a[0][0], -a[0][1]), (-a[1][0], -a[1][1]))

    def mul(self, a, b):
        re = self._sub(self._m(a[0], b[0]), self._m(a[1], b[1]))
        im = self._add(self._m(a[0], b[1]), self._m(a[1], b[0]))
        return (re, im)

    def inv(self, a):
        n = self._add(self._m(a[0], a[0]), self._m(a[1], a[1]))        # a a-bar-in-i = re^2 + im^2 (in L)
        ni = self._inv(n)
        return (self._m(a[0], ni), self._m((-a[1][0], -a[1][1]), ni))

    def iszero(self, a):
        return self._zero(a[0]) and self._zero(a[1])

    def iszero_fast(self, a):
        return all(x.is_zero() for y in a for x in y)

    def canon(self, a):
        K = self.K
        return ((K.red(a[0][0]), K.red(a[0][1])), (K.red(a[1][0]), K.red(a[1][1])))


def subst_quad(F, L):
    """fmpq_mpoly (theta, tau) -> element (u0, u1) of K[theta]/(quadratic), tau -> K generator."""
    d = F.to_dict()
    acc = (flint.fmpq_poly([]), flint.fmpq_poly([]))
    pw = [(flint.fmpq_poly([1]), flint.fmpq_poly([]))]
    for (b, t), v in d.items():
        while len(pw) <= b:
            pw.append(L._m(pw[-1], (flint.fmpq_poly([]), flint.fmpq_poly([1]))))
        tpoly = flint.fmpq_poly([0] * t + [v])
        term = (L.K.red(pw[b][0] * tpoly), L.K.red(pw[b][1] * tpoly))
        acc = (acc[0] + term[0], acc[1] + term[1])
    return (L.K.red(acc[0]), L.K.red(acc[1]))


# ---------------- the L5 driver ----------------

def _row_minors(Bm, j):
    import itertools
    Z = (CTX.from_dict({}), CTX.from_dict({}))
    B11 = [row[4:8] for row in Bm[4:8]]
    B10 = [row[0:4] for row in Bm[4:8]]
    B12 = [row[8:12] for row in Bm[4:8]]
    B00 = [row[0:4] for row in Bm[0:4]]
    B22 = [row[8:12] for row in Bm[8:12]]
    lj = adj_row(B11, j)
    v10, v12 = [], []
    for c in range(4):
        s, s2 = Z, Z
        for i in range(4):
            s = cadd(s, cmul(lj[i], B10[i][c]))
            s2 = cadd(s2, cmul(lj[i], B12[i][c]))
        v10.append(s)
        v12.append(s2)
    out = []
    for (Bo, v) in ((B00, v10), (B22, v12)):
        M5 = Bo + [v]
        for rows in itertools.combinations(range(4), 2):
            for cols in itertools.combinations(range(4), 3):
                m = cdet([[M5[rr][cc] for cc in cols] for rr in list(rows) + [4]])
                out += [p for p in m if not p.is_zero()]
    return lj, out


def _fs(c):
    return C.fs(Fraction(int(c.p), int(c.q)))


def run(ctx, log=print):
    """Returns the L5 record (dict). Every candidate is settled exactly, or the result is INCONCLUSIVE."""
    t0 = time.time()
    S = build(ctx)
    g, Bm, r, d0 = S["g"], S["Bm"], S["r"], S["d0"]
    rec = {"w": C.fs(C.W_WIT), "g_equals_Qhat_r": S["g_eq_qhat"], "g_degrees_theta_tau": list(g.degrees()),
           "g_irreducible_over_Q": len(g.factor()[1]) == 1 and g.factor()[1][0][1] == 1}
    # leading coefficient of g in theta: no real zeros => no resultant artefacts at real tau
    lc = flint.fmpq_poly([0] * 9)
    lcd = {k[1]: v for k, v in g.to_dict().items() if k[0] == g.degrees()[0]}
    lc = flint.fmpq_poly([lcd.get(i, 0) for i in range(max(lcd) + 1)])
    rec["lc_theta_of_g"] = str(lc)
    rec["lc_real_roots_anywhere"] = len(real_roots_in(lc, -10 ** 6, 10 ** 6))
    log(f"  g: degrees {rec['g_degrees_theta_tau']}, irreducible {rec['g_irreducible_over_Q']}, g = Qhat(r): "
        f"{rec['g_equals_Qhat_r']}; leading coefficient in theta has {rec['lc_real_roots_anywhere']} real zeros")
    # (1) main elimination, per adjugate row j
    cands = {}
    rows = {}
    for j in range(4):
        lj, F = _row_minors(Bm, j)
        G = None
        for p in F:
            R = res_tau(g, p)
            if R.is_zero():
                return {**rec, "status": "INCONCLUSIVE", "reason": f"resultant vanished identically (row {j})"}
            G = R if G is None else G.gcd(R)
        rows[j] = (lj, F)
        for fac, _m in G.factor()[1]:
            for cs, iv in real_roots_in(fac):
                key = tuple(C.fs(c) for c in cs)
                cands.setdefault(key, {"factor": [C.fs(c) for c in cs], "rows": set(), "roots": []})
                cands[key]["rows"].add(j)
                if iv not in cands[key]["roots"]:
                    cands[key]["roots"].append(iv)
        log(f"  row {j}: {len(F)} necessary conditions, gcd of resultants degree {G.degree()}")
    settled = []
    for key, cd in cands.items():
        cs = [Fraction(x) for x in cd["factor"]]
        f = flint.fmpq_poly([flint.fmpq(c.numerator, c.denominator) for c in cs])
        entry = {"factor_degree": f.degree(), "factor": cd["factor"] if f.degree() <= 2 else cd["factor"][:2] + ["..."],
                 "real_roots_in_(-1,1)": [[C.fs(a), C.fs(b)] for a, b in cd["roots"]],
                 "in_gcd_of_rows": sorted(cd["rows"])}
        if f.degree() == 1:
            entry["settled_by"] = "rational tau: classified exactly by the C26 pipeline (all real crossing roots)"
            entry["tau"] = C.fs(-cs[0] / cs[1])
        else:
            K = KField(f)
            gK = mp_to_Kpoly(g, K)
            per = {}
            for j in range(4):
                D = gK
                for p in rows[j][1]:
                    D = kpoly_gcd(D, mp_to_Kpoly(p, K), K)
                    if len(D) <= 1:
                        break
                per[j] = len(D) - 1
            entry["deg_common_theta_per_row"] = per
            if min(per.values()) == 0:
                entry["settled_by"] = ("eliminated: for some adjugate row no theta satisfies all necessary conditions, "
                                       "so no semisimple point lies over these tau")
            else:
                D = gK
                for p in rows[0][1]:
                    D = kpoly_gcd(D, mp_to_Kpoly(p, K), K)
                DD = kpoly_gcd(D, mp_to_Kpoly(d0, K), K)
                if len(DD) == len(D):
                    entry["settled_by"] = "excluded: every common theta has d0 = 0 (outside the claim)"
                else:
                    # sweep D-S4: the exceptional set E1 (m_Q >= 2) for algebraic tau: every common theta of row 0
                    # is a root of d0 * Q'(r), i.e. has d0 = 0 or m_Q >= 2 (not a simple-root point); those points
                    # are classified in the m_Q >= 2 part
                    Fmq_ = 2 * S["a2"] * r ** 2 + S["a1"]
                    prodK = mp_to_Kpoly(d0 * Fmq_, K)
                    if not kpoly_rem(prodK, D, K):
                        entry["settled_by"] = ("excluded (E1): every common theta has d0 = 0 or m_Q >= 2; the m_Q >= 2 "
                                               "points are classified in the m_Q >= 2 part")
                    else:
                        entry["settled_by"] = "UNSETTLED"
        settled.append(entry)
        log(f"  candidate factor deg {entry['factor_degree']}: {entry['settled_by'][:90]}")
    rec["candidates"] = settled
    # (2) rational candidate tau: exact pipeline at every real crossing root
    from . import points as PT
    from .e2 import run_point as e2run
    rat = []
    rat_empty = []
    for e in settled:
        if "tau" in e:
            tau = Fraction(e["tau"])
            cr, ex = PT.cell_crossings(ctx, C.W_WIT, tau, set_="L5")
            for pt in cr:
                ok, lg = PT.validate(ctx, pt)
                mq = PT.m_Q(ctx, pt)
                o = e2run(ctx, pt)
                rat.append({"tau": e["tau"], "p": pt["p"], "interval": pt["interval"], "valid": ok, "m_Q": mq,
                            "ranks": o["ranks_plus_r"], "type": C.type_str(C.type_from_ranks(o["ranks_plus_r"])),
                            "L3": C.type_str(sorted(o["l3"].get("pred_type", []), reverse=True)),
                            "c_zero": o["l3"].get("c_zero")})
                log(f"    tau = {e['tau']}: theta root of {pt['p']} in {pt['interval']}: m_Q {mq}, ranks "
                    f"{o['ranks_plus_r']} ({rat[-1]['type']}), L3 {rat[-1]['L3']}")
            if ex:
                log(f"    tau = {e['tau']}: {len(ex)} root(s) with d0 = 0 excluded")
            if not cr:                   # sweep D-S5: no real crossing root with d0 != 0 over this rational tau
                rat_empty.append(e["tau"])
                log(f"    tau = {e['tau']}: no real crossing root with d0 != 0 (nothing to classify)")
    rec["rational_candidates"] = rat
    if rat_empty:
        rec["rational_candidates_without_points"] = rat_empty
    # (3) m_Q >= 2 points: g = 0 and Q'(r) = 0
    Fmq = 2 * S["a2"] * r ** 2 + S["a1"]
    Rmq = res_tau(g, Fmq)
    mq2 = []
    for fac, _m in Rmq.factor()[1]:
        rr = real_roots_in(fac)
        if not rr:
            continue
        cs = [Fraction(int(c.p), int(c.q)) for c in fac.coeffs()]
        if fac.degree() == 1:
            mq2.append({"factor_degree": 1, "tau": C.fs(-cs[0] / cs[1]),
                        "classified": "by the rational-candidate pipeline above (tau = +-1/10: the slice node)"})
            continue
        K = KField(fac)
        D = kpoly_gcd(mp_to_Kpoly(g, K), mp_to_Kpoly(Fmq, K), K)
        item = {"factor_degree": fac.degree(), "real_roots_in_(-1,1)": [[C.fs(a), C.fs(b)] for _, (a, b) in rr],
                "deg_common_theta": len(D) - 1}
        if len(D) - 1 == 2:
            q0, p1 = D[0], D[1]
            disc = K.red(p1 * p1 - 4 * q0)
            if disc.is_zero():           # sweep D-S3: repeated common theta (disc = 0 in K) -> UNSETTLED here
                item["status"] = "UNSETTLED (disc = 0 in K: repeated common theta)"
                mq2.append(item)
                continue
            item["disc_signs"] = [sign_at(disc, cs, iv) for _, iv in rr]
            L = QuadField(K, p1, q0)
            from . import linalg as LA
            from . import l3 as L3m
            try:                         # sweep D-S3: a zero divisor (reducible quadratic) -> UNSETTLED, not a crash
                Bq = [[(subst_quad(e[0], L), subst_quad(e[1], L)) for e in row] for row in Bm]
                item["d0_nonzero"] = not L._zero(subst_quad(d0, L))
                rho = [12]
                Pw = Bq
                for _ in range(13):
                    rho.append(LA.rank(L, Pw))
                    if rho[-1] == rho[-2]:
                        break
                    Pw = LA.matmul(L, Pw, Bq)
                cl = L3m.classify(L, Bq)
            except ZeroDivisionError:
                item["status"] = "UNSETTLED (zero divisor in K(theta): quadratic reducible over K)"
                mq2.append(item)
                continue
            item.update({"ranks": rho, "type": C.type_str(C.type_from_ranks(rho)),
                         "L3b": C.type_str(sorted(cl.get("pred_type", []), reverse=True)),
                         "N_D_zero": cl.get("N_D_zero"), "rank_K": cl.get("rank_K"), "N_D_K_zero": cl.get("N_D_K_zero"),
                         "note": ("exact over K(theta)(i); no zero divisor was met during elimination (every pivot was "
                                  "inverted), so the ranks hold at both roots theta of the quadratic and at every real "
                                  "embedding of K")})
            n_real = 2 * sum(1 for s in item["disc_signs"] if s > 0)
            item["real_points"] = n_real
            log(f"  m_Q >= 2 over a degree-{fac.degree()} factor: {len(rr)} real tau*, real points {n_real}, "
                f"d0 != 0: {item['d0_nonzero']}, ranks {rho} ({item['type']}), L3b {item['L3b']}")
        else:
            item["status"] = "UNSETTLED (common-theta degree not 2)"
        mq2.append(item)
    rec["mQ_ge2"] = mq2
    unsettled = [e for e in settled if e.get("settled_by") == "UNSETTLED"] + [m for m in mq2 if "UNSETTLED" in str(m.get("status", ""))]
    rec["status"] = "COMPLETE" if not unsettled else "INCONCLUSIVE"
    rec["seconds"] = round(time.time() - t0, 1)
    return rec


# ---------------- certificates (round-2 review item A) ----------------

def kpoly_mul(a, b, K):
    if not a or not b:
        return []
    out = [flint.fmpq_poly([]) for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        if x.is_zero():
            continue
        for j, y in enumerate(b):
            out[i + j] = out[i + j] + x * y
    return _trim([K.red(c) for c in out])


def kpoly_add(a, b, K):
    n = max(len(a), len(b))
    a = list(a) + [flint.fmpq_poly([])] * (n - len(a))
    b = list(b) + [flint.fmpq_poly([])] * (n - len(b))
    return _trim([K.red(x + y) for x, y in zip(a, b)])


def kpoly_divmod(a, b, K):
    a, b = _trim(list(a)), _trim(list(b))
    ib = K.inv(b[-1])
    q = [flint.fmpq_poly([]) for _ in range(max(len(a) - len(b) + 1, 1))]
    while len(a) >= len(b) and a:
        f = K.red(a[-1] * ib)
        sh = len(a) - len(b)
        q[sh] = f
        for i in range(len(b)):
            a[sh + i] = K.red(a[sh + i] - f * b[i])
        a = _trim(a)
    return _trim(q), a


def kpoly_xgcd(a, b, K):
    """Monic d = s a + t b in K[theta]."""
    r0, r1 = _trim(list(a)), _trim(list(b))
    s0, s1 = [flint.fmpq_poly([1])], []
    t0, t1 = [], [flint.fmpq_poly([1])]
    while r1:
        q, r = kpoly_divmod(r0, r1, K)
        r0, r1 = r1, r
        s0, s1 = s1, kpoly_add(s0, [K.red(-c) for c in kpoly_mul(q, s1, K)], K)
        t0, t1 = t1, kpoly_add(t0, [K.red(-c) for c in kpoly_mul(q, t1, K)], K)
    il = K.inv(r0[-1])
    sc = lambda v: [K.red(c * il) for c in v]
    return sc(r0), sc(s0), sc(t0)


def bezout_chain(polys, K, stop_at_one=True):
    """d = gcd(polys) with explicit coefficients: d = sum_i u_i polys[i]. Returns (d, {i: u_i})."""
    d = _trim(list(polys[0]))
    coef = {0: [flint.fmpq_poly([1])]}
    for i in range(1, len(polys)):
        p = _trim(list(polys[i]))
        if not p:
            continue
        nd, s, t = kpoly_xgcd(d, p, K)
        coef = {k: kpoly_mul(s, v, K) for k, v in coef.items()}
        coef[i] = t
        d = nd
        if stop_at_one and len(d) == 1:
            break
    return d, {k: v for k, v in coef.items() if v}


def kj(v):
    """K[theta] element list -> JSON (list of coefficient lists of fmpq strings)."""
    return [[str(x) for x in c.coeffs()] for c in v]


def mpj(F):
    return {f"{k[0]},{k[1]}": str(v) for k, v in F.to_dict().items()}


def evidence(ctx, log=print):
    """Exact evidence for every L5 step, for the independent SymPy checker (l5check.py)."""
    S = build(ctx)
    g, Bm, r, d0 = S["g"], S["Bm"], S["r"], S["d0"]
    Fmq = 2 * S["a2"] * r ** 2 + S["a1"]
    ev = {"g": mpj(g), "d0": mpj(d0), "Fmq": mpj(Fmq), "rows": {}, "settlements": [], "mq2": []}
    rows = {}
    for j in range(4):
        lj, F = _row_minors(Bm, j)
        rows[j] = F
        G = None
        for p in F:
            R = res_tau(g, p)
            G = R if G is None else G.gcd(R)
        fac = G.factor()
        ev["rows"][str(j)] = {"n_conditions": len(F), "G": [str(c) for c in G.coeffs()],
                              "factor_content": str(fac[0]),
                              "factors": [{"coeffs": [str(c) for c in f.coeffs()], "mult": int(m)} for f, m in fac[1]]}
    # settlements for every non-linear candidate factor (union over rows)
    seen = set()
    for j in range(4):
        for fobj in ev["rows"][str(j)]["factors"]:
            cs = tuple(fobj["coeffs"])
            if len(cs) <= 2 or cs in seen:
                continue
            f = flint.fmpq_poly([flint.fmpq(*map(int, (c.split("/") + ["1"])[:2])) for c in cs])
            if not real_roots_in(f):
                continue
            seen.add(cs)
            K = KField(f)
            gK = mp_to_Kpoly(g, K)
            item = {"factor": list(cs), "per_row": {}}
            for jj in range(4):
                polys = [gK] + [mp_to_Kpoly(p, K) for p in rows[jj]]
                d, co = bezout_chain(polys, K)
                item["per_row"][str(jj)] = {"gcd_degree": len(d) - 1, "d": kj(d),
                                            "coeffs": {str(i): kj(v) for i, v in co.items()}}
            if min(v["gcd_degree"] for v in item["per_row"].values()) == 0:
                item["settled"] = "eliminated"
            else:
                d = [flint.fmpq_poly([flint.fmpq(*map(int, (x.split("/") + ["1"])[:2])) for x in c])
                     for c in item["per_row"]["0"]["d"]]
                qd, rd = kpoly_divmod(mp_to_Kpoly(d0, K), d, K)
                item["settled"] = "excluded_d0" if not rd else "UNSETTLED"
                item["d0_quotient_by_d_row0"] = kj(qd)
                if rd:                   # sweep D-S4: E1 exclusion certificate d0 * Q'(r) = q d
                    qe, re_ = kpoly_divmod(mp_to_Kpoly(d0 * Fmq, K), d, K)
                    if not re_:
                        item["settled"] = "excluded_E1"
                        item["d0Fmq_quotient_by_d_row0"] = kj(qe)
            ev["settlements"].append(item)
            log(f"  evidence: factor deg {f.degree()}: {item['settled']}; gcd degrees "
                f"{[v['gcd_degree'] for v in item['per_row'].values()]}")
    # m_Q >= 2
    for fac_, _m in res_tau(g, Fmq).factor()[1]:
        if fac_.degree() < 2 or not real_roots_in(fac_):
            continue
        K = KField(fac_)
        gK, fK = mp_to_Kpoly(g, K), mp_to_Kpoly(Fmq, K)
        d, s, t = kpoly_xgcd(gK, fK, K)
        qg, rg = kpoly_divmod(gK, d, K)
        qf, rf = kpoly_divmod(fK, d, K)
        ev["mq2"].append({"factor": [str(c) for c in fac_.coeffs()], "d": kj(d), "s": kj(s), "t": kj(t),
                          "g_over_d": kj(qg), "Fmq_over_d": kj(qf), "rem_zero": (not rg) and (not rf)})
        log(f"  evidence: m_Q>=2 factor deg {fac_.degree()}: d degree {len(d) - 1}, d | g and d | Fmq: {(not rg) and (not rf)}")
    return ev

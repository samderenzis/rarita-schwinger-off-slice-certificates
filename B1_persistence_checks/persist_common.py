# GEN43 persistence checks, shared code (exploratory; Claude-written 2026-11-29). Standard library only.
# Reuses the project's exact verifier (gen43_trackb.mv) read-only. Nothing in gen43_trackb is modified.
"""Common set-up for C1, C2 and C6 of GEN43_PERSISTENCE_ARGUMENT_DRAFT_v2.

The four points P_i are read from the shipped, certified B36 certificates: mu = +sqrt(w), w = 823/47648 (witness),
tau_i rational, theta = mu*eps a real algebraic number (polynomial p, rational isolating interval).  As in the
verifier's B36 handler, d0*A has monomials mu^a eps^b with a - b even, so every entry is a polynomial in theta.
"""
import glob
import json
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)

from gen43_trackb.mv import poly as UP                                    # noqa: E402
from gen43_trackb.mv.aeval import AEval                                    # noqa: E402
from gen43_trackb.mv.g5_claims import _model, _restricted                  # noqa: E402
from gen43_trackb.mv.g5_claims_b3 import _checked_qhat, _y_coeffs          # noqa: E402
from gen43_trackb.mv.g5_claims_b5 import _to_theta, _mp_to_theta          # noqa: E402
from gen43_trackb.mv.mpoly import MPoly                                    # noqa: E402

CERT_DIR = os.path.join(ROOT, "gen43_trackb", "stageb", "certificates")


def b36_files():
    fs = sorted(glob.glob(os.path.join(CERT_DIR, "G5-B36-offslice-crossing-*.json")))
    if len(fs) != 4:
        raise SystemExit(f"expected 4 B36 certificates, found {len(fs)}")
    return fs


def b20_g():
    with open(os.path.join(CERT_DIR, "G5-B20-crossing-poly-and-disc.json"), encoding="utf-8") as fh:
        c = json.load(fh)
    return MPoly.from_json(c["objects"]["claimed_g"])


def mp_var(i):
    return MPoly.var(4, i)


def r_poly():
    """r = 1 + tau^2 as an MPoly in (x, mu, eps, tau)."""
    t = mp_var(3)
    return MPoly.const(4, 1) + t * t


def load_point(path):
    """Return a dict with the point data, the AEVAL state and the exact objects (verifier code)."""
    with open(path, encoding="utf-8") as fh:
        c = json.load(fh)
    o = c["objects"]
    M, _ = _model(c)
    w, t0 = Fraction(o["point"]["w"]), Fraction(o["point"]["tau"])
    p = [Fraction(z) for z in o["theta"]["p"]]
    lo, hi = (Fraction(z) for z in o["theta"]["interval"])
    ae = AEval(p, lo, hi)
    qh, _ = _checked_qhat(c, M)          # verifies claimed Qhat against the verifier's own middle block
    R = _restricted(M)
    return {"name": os.path.basename(path), "cert": c, "M": M, "w": w, "tau": t0, "ae": ae, "qh": qh, "R": R,
            "r": 1 + t0 * t0}


def g_from_qhat(qh):
    """g = Qhat(x = r) = a2 r^4 + a1 r^2 + a0, as an MPoly in (x, mu, eps, tau) with x absent."""
    a0, a1, a2 = _y_coeffs(qh)
    r = r_poly()
    r2 = r * r
    return a2 * r2 * r2 + a1 * r2 + a0


def theta_poly(mp, P):
    return _mp_to_theta(mp, P["w"], P["tau"])


def theta_float(P, digits=40):
    ae = P["ae"]
    ae.refine(Fraction(1, 10 ** digits))
    iv = ae.interval()
    return (iv.lo + iv.hi) / 2


def dA_theta(P):
    """12x12 matrix d0*A at the point: entries (re, im) polynomials in theta reduced by AEVAL; and d0 (real)."""
    ae = P["ae"]
    At = P["R"]["At"]
    Am = [[tuple(ae._reduce(z) for z in _to_theta(e, P["w"], P["tau"])) for e in row] for row in At]
    D0, D0i = _to_theta(P["R"]["d0"], P["w"], P["tau"])
    if D0i:
        raise SystemExit("d0 not real")
    return Am, ae._reduce(D0)


# ---- Gaussian-rational polynomials in theta, reduced modulo the AEVAL polynomial (no inversion) ----
def cadd(a, b):
    return (UP.add(a[0], b[0]), UP.add(a[1], b[1]))


def csub(a, b):
    return (UP.sub(a[0], b[0]), UP.sub(a[1], b[1]))


def cmul(a, b, ae):
    re = UP.sub(UP.mul(a[0], b[0]), UP.mul(a[1], b[1]))
    im = UP.add(UP.mul(a[0], b[1]), UP.mul(a[1], b[0]))
    return (ae._reduce(re), ae._reduce(im))


CZERO = (UP.norm([]), UP.norm([]))


def berkowitz_det(Mx, ae):
    """Division-free determinant (Berkowitz) of a square matrix over Q(i)[theta]/(p_cur)."""
    n = len(Mx)
    one = (UP.norm([Fraction(1)]), UP.norm([]))
    # vector of char-poly coefficients, built up over leading principal submatrices
    C = [one, csub(CZERO, Mx[0][0])]          # for the 1x1 case: x - a11
    for k in range(1, n):
        a = Mx[k][k]
        R = [Mx[k][j] for j in range(k)]          # row k, cols < k
        S = [Mx[i][k] for i in range(k)]          # col k, rows < k
        A = [[Mx[i][j] for j in range(k)] for i in range(k)]
        # Toeplitz column: 1, -a, -R S, -R A S, -R A^2 S, ...
        col = [one, csub(CZERO, a)]
        v = S
        for _ in range(k):
            s = CZERO
            for j in range(k):
                s = cadd(s, cmul(R[j], v[j], ae))
            col.append(csub(CZERO, s))
            v = [CZERO if False else _row_dot(A[i], v, ae) for i in range(k)]
        # new coefficients = Toeplitz(col) * C   (lower-triangular, size (k+2) x (k+1))
        newC = []
        for i in range(k + 2):
            s = CZERO
            for j in range(min(i, k) + 1):
                if i - j < len(col):
                    s = cadd(s, cmul(col[i - j], C[j], ae))
            newC.append(s)
        C = newC
    det = C[n]
    if n % 2:
        det = csub(CZERO, det)
    return det


def _row_dot(row, v, ae):
    s = CZERO
    for j in range(len(v)):
        if (row[j][0] or row[j][1]) and (v[j][0] or v[j][1]):
            s = cadd(s, cmul(row[j], v[j], ae))
    return s

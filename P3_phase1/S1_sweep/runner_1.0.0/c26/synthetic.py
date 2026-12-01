"""Synthetic Jordan tests (v3 section 5, item 6 (i-b)); Claude-written. 7 cases x 3 draws = 21.

Each matrix is built in canonical block coordinates with a KNOWN Jordan type at r, then conjugated by a random
block-diagonal similarity diag(S0, S1, S2) (which preserves the B07 zero pattern). The L3/L3b code must predict the
known type, and the direct rank sequence must match it. Entries are exact in Q(i).
"""
import random
from fractions import Fraction

from . import common as C
from . import l3 as L3
from . import linalg as LA
from .fields import QQI

CASES = [
    ("m=1, c=0", 1, None, 0, [1, 1, 1, 1, 1]),
    ("m=1, c!=0", 1, None, 1, [2, 1, 1, 1]),
    ("m=2, N_D=0, rank K=0", 2, False, 0, [1] * 6),
    ("m=2, N_D=0, rank K=1", 2, False, 1, [2, 1, 1, 1, 1]),
    ("m=2, N_D=0, rank K=2", 2, False, 2, [2, 2, 1, 1]),
    ("m=2, N_D!=0, N_D K=0", 2, True, "ker", [2, 1, 1, 1, 1]),
    ("m=2, N_D!=0, N_D K!=0", 2, True, "full", [3, 1, 1, 1]),
]


def _rq(rng):
    return Fraction(rng.randint(-6, 6), rng.randint(1, 4))


def _rqi(rng):
    return (_rq(rng), Fraction(rng.randint(-2, 2)))


def _inv_mat(F, rng, n=4):
    while True:
        S = [[_rqi(rng) for _ in range(n)] for _ in range(n)]
        if LA.rank(F, S) == n:
            return S


def build(case, rng, r=Fraction(3, 2), tiny=None):
    F = QQI()
    name, m, nd, rk, want = case
    Z = F.zero()
    A = [[Z for _ in range(12)] for _ in range(12)]
    # block I and III: diag(r, r, -r, -r)
    for b in (0, 8):
        for k, v in enumerate([r, r, -r, -r]):
            A[b + k][b + k] = F.make(v)
    # block II: r-part in coords 4..4+m-1, others distinct
    others = [Fraction(5), Fraction(-7), Fraction(11), Fraction(13)]
    diag = [r] * m + others[: 4 - m]
    for k, v in enumerate(diag):
        A[4 + k][4 + k] = F.make(v)
    if nd:
        A[4][5] = F.one()                                   # Jordan block [[r,1],[0,r]]: (A-r) e5 = e4
    # couplings: rows of block II, columns of blocks I and III
    for i in range(4, 8):
        for j in list(range(0, 4)) + list(range(8, 12)):
            A[i][j] = (_rqi(rng) if not (i < 4 + m and j in (0, 1, 8, 9)) else Z)
    # resonant couplings: rows 4..4+m-1 (r-space of II) x columns U = {0,1}, W = {8,9}
    res_rows = list(range(4, 4 + m))
    if m == 1:
        if rk == 1:
            A[4][0] = tiny if tiny is not None else _nz(rng)
    else:
        if rk in (1, "ker"):                              # one nonzero row: row 4 (= ker N_D direction e4)
            A[4][1] = _nz(rng)
        elif rk == 2:
            A[4][0], A[5][9] = _nz(rng), _nz(rng)
        elif rk == "full":                                # row 5 nonzero: image not in ker N_D
            A[5][8] = _nz(rng)
    # random block-diagonal similarity
    S = [_inv_mat(F, rng) for _ in range(3)]
    Si = [LA.inverse(F, s) for s in S]
    Tm = [[Z for _ in range(12)] for _ in range(12)]
    Ti = [[Z for _ in range(12)] for _ in range(12)]
    for b in range(3):
        for i in range(4):
            for j in range(4):
                Tm[4 * b + i][4 * b + j] = S[b][i][j]
                Ti[4 * b + i][4 * b + j] = Si[b][i][j]
    A2 = LA.matmul(F, LA.matmul(F, Tm, A), Ti)
    return F, A2, r, want


def _nz(rng):
    while True:
        x = _rqi(rng)
        if x != (0, 0):
            return x


def run(seed=20261201, draws=3):
    rng = random.Random(seed)
    res = []
    for case in CASES:
        for d in range(draws):
            F, A, r, want = build(case, rng)
            Bm = LA.sub_scalar_identity(F, A, F.make(r))
            rho = [12]
            Pw = Bm
            for _ in range(13):
                rho.append(LA.rank(F, Pw))
                if rho[-1] == rho[-2]:
                    break
                Pw = LA.matmul(F, Pw, Bm)
            cl = L3.classify(F, Bm)
            ok = (sorted(want, reverse=True) == C.type_from_ranks(rho)
                  and cl.get("applicable") and sorted(cl["pred_type"], reverse=True) == sorted(want, reverse=True))
            res.append({"case": case[0], "draw": d + 1, "want": C.type_str(sorted(want, reverse=True)),
                        "ranks": rho, "direct": C.type_str(C.type_from_ranks(rho)),
                        "l3": C.type_str(sorted(cl.get("pred_type", []), reverse=True)), "pass": bool(ok)})
    return res

"""Engine E3 (Claude-written): NUM corroboration only. mpmath, 60 digits.
The six smallest singular values of A - (r + delta) I at delta = 1e-10, 1e-15, 1e-20, with A = (d0 A)/d0 from E2's
exact theta-polynomials evaluated at theta (enclosed to < 1e-70 by exact bisection). The log-slope of each singular
value against delta reads the block sizes (a size-k block gives one value ~ delta^k; paper 2, C7). Never evidence
for EXACT claims.
"""
from fractions import Fraction

import mpmath as mp

from .e2 import matrices


def run_point(ctx, pt):
    mp.mp.dps = 60
    ae, cm, Am, D0 = matrices(ctx, pt)
    UP = ctx.V["UP"]
    ae.refine(Fraction(1, 10 ** 75))
    if ae.rational is not None:
        th = mp.mpf(ae.rational.numerator) / ae.rational.denominator
    else:
        lo, hi = ae.lo, ae.hi
        th = mp.mpf(lo.numerator) / lo.denominator / 2 + mp.mpf(hi.numerator) / hi.denominator / 2

    def ev(c):
        return mp.polyval([mp.mpf(x.numerator) / x.denominator for x in reversed(c)], th) if c else mp.mpf(0)

    d0 = ev(D0)
    A = mp.matrix(12, 12)
    for i in range(12):
        for j in range(12):
            A[i, j] = mp.mpc(ev(Am[i][j][0]), ev(Am[i][j][1])) / d0
    tau = Fraction(pt["tau"])
    r = mp.mpf(1) + mp.mpf(tau.numerator) ** 2 / mp.mpf(tau.denominator) ** 2
    deltas = [mp.mpf("1e-10"), mp.mpf("1e-15"), mp.mpf("1e-20")]
    svs = []
    for d in deltas:
        Bm = A - (r + d) * mp.eye(12)
        s = mp.svd_c(Bm, compute_uv=False)
        svs.append(sorted([s[k] for k in range(12)])[:6])
    slopes = []
    for k in range(6):
        sl = mp.log(svs[2][k] / svs[0][k]) / mp.log(deltas[2] / deltas[0])
        slopes.append(float(sl))
    rounded = [round(s) for s in slopes]
    from collections import Counter
    cnt = Counter(x for x in rounded if x >= 1)
    blocks = []
    for k, n in cnt.items():
        blocks += [k] * n
    return {"smallest6_at_delta": [[mp.nstr(x, 5) for x in row] for row in svs],
            "slopes": [round(s, 3) for s in slopes], "blocks_read": sorted(blocks, reverse=True),
            "label": "NUM"}

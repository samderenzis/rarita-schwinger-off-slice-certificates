"""NUM cross-check of the L5 m_Q >= 2 points (Claude-written): an independent code path.
The E1 model (bhmap_defs: full 16x16 P via Model.Psym, L via Model.Lsym) is evaluated numerically (mpmath, 90
digits) at the points, ker L is found numerically (SVD), T = B^H P B on an orthonormal basis B of ker L (numerical
projection only), and the singular values of T - (r + delta) I are read for their delta-scaling. NUM, not EXACT.
"""
import mpmath as mp
import sympy as sp

from . import e1 as E1


def svd_scaling(tau, theta, w, dps=90, deltas=("1e-8", "1e-12", "1e-16")):
    mp.mp.dps = dps
    bd, Mo = E1._model()
    mu = mp.sqrt(mp.mpf(w.numerator) / w.denominator)
    eps = theta / mu
    xi = [2 * tau, mp.mpf(0), 1 - tau * tau, mp.mpf(0)]
    r = 1 + tau * tau
    subs = {E1.MU: sp.Float(mp.nstr(mu, dps), dps), E1.EPS: sp.Float(mp.nstr(eps, dps), dps)}
    S = [Mo.S[k].applyfunc(lambda e: sp.N(e.subs(subs), dps)) for k in range(5)]
    S0i = S[0].inv()
    xis = [sp.Float(mp.nstr(x, dps), dps) for x in xi]
    blocks = {}
    for i in range(1, 5):
        for k in range(1, 5):
            acc = sp.zeros(4, 4)
            for j in range(1, 5):
                acc += xis[j - 1] * (bd.g3(i, j, k) - bd.g3(0, i, j) * S0i * S[k] + Mo.pip * bd.G[0] * bd.G[i] * bd.g3(0, j, k))
            blocks[(i - 1, k - 1)] = acc
    P = Mo.MMmat.inv() * bd.blk(blocks, 4, 4)
    L = bd.blk({(0, k - 1): sum((xis[j - 1] * bd.g3(0, j, k) for j in range(1, 5)), sp.zeros(4, 4)) for k in range(1, 5)}, 1, 4)
    Pm = mp.matrix([[mp.mpc(complex(0)) + mp.mpc(str(sp.re(P[a, b])), str(sp.im(P[a, b]))) for b in range(16)] for a in range(16)])
    Lm = mp.matrix([[mp.mpc(str(sp.re(L[a, b])), str(sp.im(L[a, b]))) for b in range(16)] for a in range(4)])
    Lpad = mp.matrix(16, 16)
    for a in range(4):
        for b in range(16):
            Lpad[a, b] = Lm[a, b]
    U, Sv, V = mp.svd_c(Lpad)                    # Lpad = U diag(S) V, S descending; rows 4..15 of V span ker L
    Vh = V.H
    B = mp.matrix(16, 12)
    for a in range(16):
        for c in range(12):
            B[a, c] = Vh[a, 4 + c]                # right singular vectors for the 12 zero singular values
    res_LB = mp.mnorm(Lm * B, 1)
    T = B.H * Pm * B
    res_inv = mp.mnorm(Pm * B - B * T, 1)
    out = []
    for d in deltas:
        dd = mp.mpf(d)
        s = mp.svd_c(T - (r + dd) * mp.eye(12), compute_uv=False)
        out.append(sorted([s[k] for k in range(12)])[:7])
    sl = [float(mp.log(out[-1][k] / out[0][k]) / mp.log(mp.mpf(deltas[-1]) / mp.mpf(deltas[0]))) for k in range(7)]
    return {"|L B|": mp.nstr(res_LB, 3), "|P B - B T|": mp.nstr(res_inv, 3), "slopes": [round(x, 3) for x in sl],
            "smallest_at_smallest_delta": [mp.nstr(x, 4) for x in out[-1]]}

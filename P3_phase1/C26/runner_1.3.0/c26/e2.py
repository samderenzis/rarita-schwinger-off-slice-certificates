"""Engine E2 (Claude-written): the verifier chart. A = P|ker L in the exact kernel chart of gen43_trackb.mv (read-only),
evaluated at the point exactly in Q(i)[theta]/(p) through AEVAL.

* Rank sequences of (A - r)^j and (A + r)^j use the verifier's own complex rank (_CM.rank: realified rank over
  AEVAL), the same routine as its B36 handler.
* L3/L3b use the generic C26 linear algebra on the AEField (independent of _CM.rank), so X4/X8 compare two codes.
Scaling: the verifier stores d0*A; we use Bm = d0*A - (+-r)*d0*I = d0 (A -+ r), d0 != 0 (checked), same ranks.
"""
from fractions import Fraction

from . import l3 as L3
from .fields import AEField
from .points import _ae


def matrices(ctx, pt):
    V = ctx.V
    UP = V["UP"]
    from gen43_trackb.mv.g5_claims_b5 import _CM
    w, tau = Fraction(pt["w"]), Fraction(pt["tau"])
    ae = _ae(ctx, [Fraction(c) for c in pt["p"]], [Fraction(x) for x in pt["interval"]])
    cm = _CM(ae)
    Am = [[tuple(cm.red(z) for z in V["_to_theta"](e, w, tau)) for e in row] for row in ctx.At]
    D0, D0i = V["_to_theta"](ctx.d0, w, tau)
    if D0i:
        raise RuntimeError("d0 not real")
    if ae.is_zero(D0):
        raise RuntimeError("d0 = 0 at the point")
    return ae, cm, Am, D0


def shifted(UP, Am, D0, s):
    n = len(Am)
    return [[((UP.sub(Am[i][j][0], UP.scale(D0, s)) if i == j else Am[i][j][0]), Am[i][j][1]) for j in range(n)]
            for i in range(n)]


def rank_seq(cm, Bm, n=12):
    rho = [n]
    Pw = Bm
    for _ in range(n + 1):
        rho.append(cm.rank(Pw))
        if rho[-1] == rho[-2]:
            break
        Pw = cm.mul(Pw, Bm)
    return rho


def run_point(ctx, pt, with_l3=True, mut=None):
    """Returns dict with ranks at +r and -r, and the L3/L3b block classification at +r.
    mut (planted bugs only): M1 (r -> r + 1/1000), M3 (A10[0][0] += d0, i.e. +1 in A), M3b (deviation D1: resonant
    coupling set to zero), M12 (+r used for -r)."""
    UP = ctx.V["UP"]
    ae, cm, Am, D0 = matrices(ctx, pt)
    if mut == "M3":
        Am = [list(r_) for r_ in Am]
        re, im = Am[4][0]
        Am[4][0] = (cm.red(UP.add(re, D0)), im)
    tau = Fraction(pt["tau"])
    r = 1 + tau * tau
    if mut == "M3b":
        # Deviation D1: kill the resonant coupling exactly (l A10 = 0 and l A12 = 0, so c = 0)
        from . import linalg as LA
        F = AEField(ae, UP)
        Bp0 = shifted(UP, Am, D0, r)
        Bf = [[F.make(list(e[0]), list(e[1])) for e in row] for row in Bp0]
        l = LA.left_null(F, LA.block(Bf, 4, 8, 4, 8))[0]
        k = next(i for i in range(4) if not F.iszero(l[i]))
        lk_inv = F.inv(l[k])
        Af = [[F.make(list(e[0]), list(e[1])) for e in row] for row in Am]
        for cols in (range(0, 4), range(8, 12)):
            for j in cols:
                s_ = F.zero()
                for i in range(4):
                    s_ = F.add(s_, F.mul(l[i], Af[4 + i][j]))
                Af[4 + k][j] = F.canon(F.sub(Af[4 + k][j], F.mul(s_, lk_inv)))
        Am = [[(tuple(F.canon(x)[0]), tuple(F.canon(x)[1])) for x in row] for row in Af]
        Am = [[(list(a), list(b)) for a, b in row] for row in Am]
    s_plus = r + Fraction(1, 1000) if mut == "M1" else r
    s_minus = r if mut == "M12" else -r
    Bp = shifted(UP, Am, D0, s_plus)
    Bm_ = shifted(UP, Am, D0, s_minus)
    out = {"ranks_plus_r": rank_seq(cm, Bp), "ranks_minus_r": rank_seq(cm, Bm_),
           "shift_plus": str(s_plus), "shift_minus": str(s_minus),
           "sign_check": (s_plus == r and s_minus == -r)}
    if with_l3:
        F = AEField(ae, UP)
        Bf = [[F.make(list(e[0]), list(e[1])) for e in row] for row in Bp]
        out["l3"] = L3.classify(F, Bf)
    return out

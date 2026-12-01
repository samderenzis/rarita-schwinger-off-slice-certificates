"""gen43_sweep S1: general factor-by-factor treatment of the m_Q >= 2 points (pre-registration v3, section 3.3).
Claude-written 2026-12-01. Exact; reuses the reviewed L5 objects (l5.build, res_tau, KField, kpoly_gcd, QuadField,
subst_quad, sign_at) and the reviewed linear algebra / L3b classification (linalg, l3).

For every irreducible factor f(tau) of Res_theta(g, Q'(r)) with real roots tau* in (-1, 1):
  deg f = 1 (rational tau*): every real crossing root theta at tau* goes through the exact C26 pipeline
            (validate, m_Q, E2 ranks + L3/L3b); the m_Q >= 2 points among them are recorded.
  deg f >= 2: D = gcd_theta(g, Q'(r)) over K = Q[tau]/(f).
       deg D = 1: theta0 = -D0/D1 lies in K (real at every real embedding): ranks and L3b over K(i).
       deg D = 2, disc = 0 in K: one repeated common theta = -p1/2 in K, treated as deg D = 1.
       deg D = 2, constant term 0: theta = 0 and theta = -p1, each treated as deg D = 1.
       deg D = 2 otherwise: over L = K(theta)(i) exactly as in l5.run (real iff disc > 0 at tau*, by exact sign).
       anything else, or a zero divisor: UNSETTLED -> the m_Q >= 2 part of this coupling is INCONCLUSIVE.
No zero divisor met during elimination (every pivot inverted) means the ranks hold at every real embedding.
A point is a slice point (epsilon = 0) iff theta = 0 exactly.
"""
from fractions import Fraction

import flint

from . import common as C
from . import l5 as L5
from . import linalg as LA
from . import l3 as L3m


class KiField:
    """K(i) with K = Q[tau]/(f) real: elements (re, im), each an fmpq_poly reduced mod f."""
    name = "K(i)"

    def __init__(self, K):
        self.K = K
        self.z = flint.fmpq_poly([])

    def zero(self):
        return (self.z, self.z)

    def one(self):
        return (flint.fmpq_poly([1]), self.z)

    def add(self, a, b):
        return (a[0] + b[0], a[1] + b[1])

    def sub(self, a, b):
        return (a[0] - b[0], a[1] - b[1])

    def neg(self, a):
        return (-a[0], -a[1])

    def mul(self, a, b):
        K = self.K
        return (K.red(a[0] * b[0] - a[1] * b[1]), K.red(a[0] * b[1] + a[1] * b[0]))

    def inv(self, a):
        K = self.K
        n = K.red(a[0] * a[0] + a[1] * a[1])     # nonzero for a != 0: K has a real embedding and is a field
        ni = K.inv(n)
        return (K.red(a[0] * ni), K.red(-a[1] * ni))

    def iszero(self, a):
        return self.K.red(a[0]).is_zero() and self.K.red(a[1]).is_zero()

    def iszero_fast(self, a):
        return a[0].is_zero() and a[1].is_zero()

    def canon(self, a):
        return (self.K.red(a[0]), self.K.red(a[1]))


def subst_lin(F, theta0, K):
    """fmpq_mpoly (theta, tau) -> K-element at theta = theta0 (a K-element), tau -> generator."""
    acc = flint.fmpq_poly([])
    pw = [flint.fmpq_poly([1])]
    for (b, t), v in F.to_dict().items():
        while len(pw) <= b:
            pw.append(K.red(pw[-1] * theta0))
        acc = acc + pw[b] * flint.fmpq_poly([0] * t + [v])
    return K.red(acc)


def _ranks(Fld, B):
    rho = [12]
    Pw = B
    for _ in range(13):
        rho.append(LA.rank(Fld, Pw))
        if rho[-1] == rho[-2]:
            break
        Pw = LA.matmul(Fld, Pw, B)
    return rho


def _classify(Fld, B):
    rho = _ranks(Fld, B)
    cl = L3m.classify(Fld, B)
    return {"ranks": rho, "type": C.type_str(C.type_from_ranks(rho)),
            "L3b": C.type_str(sorted(cl.get("pred_type", []), reverse=True)),
            "N_D_zero": cl.get("N_D_zero"), "rank_K": cl.get("rank_K"), "N_D_K_zero": cl.get("N_D_K_zero")}


def _lin_point(S, K, theta0):
    Ki = KiField(K)
    B = [[(subst_lin(e[0], theta0, K), subst_lin(e[1], theta0, K)) for e in row] for row in S["Bm"]]
    d0v = subst_lin(S["d0"], theta0, K)
    out = {"d0_nonzero": not K.red(d0v).is_zero(), "slice_theta_zero": K.red(theta0).is_zero()}
    out.update(_classify(Ki, B))
    return out


def _fq(c):
    return Fraction(int(c.p), int(c.q))


def run(ctx, w, log=print):
    """Returns (items, settled_all). Requires C.W_WIT == w (set by the sweep job)."""
    assert C.W_WIT == Fraction(w)
    S = L5.build(ctx)
    g, r = S["g"], S["r"]
    Fmq = 2 * S["a2"] * r ** 2 + S["a1"]
    items = []
    for fac, _m in L5.res_tau(g, Fmq).factor()[1]:
        rr = L5.real_roots_in(fac)
        if not rr:
            continue
        cs = [_fq(c) for c in fac.coeffs()]
        base = {"factor_degree": fac.degree(),
                "factor": [C.fs(c) for c in cs] if fac.degree() <= 2 else [C.fs(c) for c in cs[:2]] + ["..."],
                "factor_full": [C.fs(c) for c in cs],
                "real_roots_in_(-1,1)": [[C.fs(a), C.fs(b)] for _, (a, b) in rr]}
        if fac.degree() == 1:
            from . import points as PT
            from .e2 import run_point as e2run
            tau = -cs[0] / cs[1]
            cr, ex = PT.cell_crossings(ctx, Fraction(w), tau, set_="SWEEP-mQ2")
            pts = []
            for pt in cr:
                ok, _lg = PT.validate(ctx, pt)
                mq = PT.m_Q(ctx, pt)
                if mq < 2:
                    continue
                o = e2run(ctx, pt)
                pts.append({"tau": C.fs(tau), "p": pt["p"], "interval": pt["interval"], "valid": ok, "m_Q": mq,
                            "ranks": o["ranks_plus_r"], "type": C.type_str(C.type_from_ranks(o["ranks_plus_r"])),
                            "L3b": C.type_str(sorted(o["l3"].get("pred_type", []), reverse=True)),
                            "slice_theta_zero": [str(x) for x in pt["p"]] == ["0", "1"], "d0_nonzero": True})
            items.append({**base, "kind": "rational tau*", "points": pts, "excluded_d0": len(ex),
                          "real_points": len(pts), "status": "SETTLED"})
            log(f"  m_Q>=2 rational tau* = {C.fs(tau)}: {len(pts)} real point(s) "
                f"{[(p['type'], 'slice' if p['slice_theta_zero'] else 'off-slice') for p in pts]}")
            continue
        K = L5.KField(fac)
        D = L5.kpoly_gcd(L5.mp_to_Kpoly(g, K), L5.mp_to_Kpoly(Fmq, K), K)
        dD = len(D) - 1
        it = {**base, "deg_common_theta": dD}
        try:
            if dD == 1:
                th0 = K.red(-D[0] * K.inv(D[1]))
                it["branches"] = [{"theta": "linear", **_lin_point(S, K, th0)}]
                it["real_points"] = len(rr) if it["branches"][0]["d0_nonzero"] else 0
                it["status"] = "SETTLED"
            elif dD == 2 and K.red(D[1] * D[1] - 4 * D[0]).is_zero():
                th0 = K.red(-D[1] * K.inv(flint.fmpq_poly([2])))     # repeated common theta = -p1/2 (in K)
                it["branches"] = [{"theta": "repeated (-p1/2)", **_lin_point(S, K, th0)}]
                it["real_points"] = len(rr) if it["branches"][0]["d0_nonzero"] else 0
                it["status"] = "SETTLED"
            elif dD == 2 and K.red(D[0]).is_zero():
                br = []
                for th0, nm in ((flint.fmpq_poly([]), "theta = 0"), (K.red(-D[1]), "theta = -p1")):
                    br.append({"theta": nm, **_lin_point(S, K, th0)})
                it["branches"] = br
                it["real_points"] = len(rr) * sum(1 for b in br if b["d0_nonzero"])
                it["status"] = "SETTLED"
            elif dD == 2:
                q0, p1 = D[0], D[1]
                disc = K.red(p1 * p1 - 4 * q0)
                it["disc_signs"] = [L5.sign_at(disc, cs, iv) for _, iv in rr]
                Lq = L5.QuadField(K, p1, q0)
                B = [[(L5.subst_quad(e[0], Lq), L5.subst_quad(e[1], Lq)) for e in row] for row in S["Bm"]]
                d0ok = not Lq._zero(L5.subst_quad(S["d0"], Lq))
                it["branches"] = [{"theta": "quadratic", "d0_nonzero": d0ok, "slice_theta_zero": False,
                                   **_classify(Lq, B)}]
                it["real_points"] = 2 * sum(1 for s in it["disc_signs"] if s > 0) if d0ok else 0
                it["status"] = "SETTLED"
            else:
                it["status"] = f"UNSETTLED (common-theta degree {dD})"
        except ZeroDivisionError:
            it["status"] = "UNSETTLED (zero divisor met)"
        items.append(it)
        log(f"  m_Q>=2 factor deg {fac.degree()}: {len(rr)} real tau*, common-theta degree {dD}, "
            f"{it['status']}, real points {it.get('real_points')}, "
            f"types {[(b['type'], b['L3b'], 'slice' if b['slice_theta_zero'] else 'off') for b in it.get('branches', [])]}")
    settled = all(i["status"] == "SETTLED" for i in items)
    return items, settled

"""GEN43 Paper 3, stage S2: the certificate-free context ctx_free(b2, m2) (pre-registration v7, section 2.1).
Claude-written 2026-12-02.

Everything C26/S1 took from pinned certificates at the paper's point is recomputed here from the verifier's own model
g5.model("ray", 1, b2, m2) (frozen, read-only), with the S3 structure() method:
  - the restricted symbol d0*A and d0 (g5_claims._restricted);
  - Qhat from det(x d0 - d0 A_11) = d0^3 Qhat (exact division);
  - g = Qhat(r), r = 1 + tau^2.
No certificate file is opened here. B07, B08 and B09 are re-derived by the frozen handlers on a certificate-like
object naming this point (structure()).
"""
import hashlib
import json
import time
from fractions import Fraction

PAPER = (Fraction(1, 3), Fraction(823, 142944))
MUTANT = None            # S2 planted bugs only: "Q-M1" (pinned g at a non-paper point), "Q-M5" (Qhat from block 0)
_CACHE = {}


def certlike(b2, m2, extra=None):
    from gen43_trackb.mv import g5 as G
    o = {"mode": "ray", "model": {"b1": "1", "b2": _fs(b2), "m2": _fs(m2)}}
    o.update(extra or {})
    return {"objects": o, "variables": {"names": list(G.RAY_VARS), "branch": "lam=+sqrt(lam2) > 0 <=> mu > 0"}}


def _fs(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def compute(b2, m2):
    """(M, R, qh, (a0, a1, a2), g) at (b2, m2), all from the verifier's model; cached per process."""
    key = (Fraction(b2), Fraction(m2), MUTANT)
    if key in _CACHE:
        return _CACHE[key]
    from gen43_trackb.mv import g5 as G
    from gen43_trackb.mv.g5_claims import _restricted, _drop_pip
    from gen43_trackb.mv.g5_claims_b3 import _y_coeffs
    from gen43_trackb.mv.gpoly import GPoly, det_cofactor
    from gen43_trackb.mv.mpoly import MPoly
    M = G.model("ray", 1, Fraction(b2), Fraction(m2))
    R = _restricted(M)
    X = [[_drop_pip(e) for e in row] for row in R["At"]]
    D = _drop_pip(R["d0"])
    xd = GPoly.var(4, 0) * D
    blk = range(0, 4) if MUTANT == "Q-M5" else range(4, 8)         # Q-M5: Qhat taken from the wrong diagonal block
    mid = det_cofactor([[(xd if i == j else GPoly(4)) - X[i][j] for j in blk] for i in blk])
    if not mid.im().is_zero():
        raise RuntimeError("ctx_free: middle-block determinant not real")
    Dr = D.re()
    D3 = Dr * Dr * Dr
    qh = mid.re().exact_div(D3)
    if not (qh * D3 - mid.re()).is_zero():
        raise RuntimeError("ctx_free: det(x d0 - d0 A_11) is not d0^3 times a polynomial")
    a0, a1, a2 = _y_coeffs(qh)
    t = MPoly(4, {(0, 0, 0, 2): Fraction(1)})
    r = MPoly(4, {(0, 0, 0, 0): Fraction(1)}) + t
    r2 = r * r
    g = a2 * r2 * r2 + a1 * r2 + a0
    if MUTANT == "Q-M1" and (Fraction(b2), Fraction(m2)) != PAPER:
        from . import common as C            # planted: silently use the pinned B20 g at a non-paper point
        c20 = C.load_cert("G5-B20-crossing-poly-and-disc.json")
        g = MPoly.from_json(c20["objects"]["claimed_g"])
    out = {"M": M, "R": R, "qh": qh, "a": (a0, a1, a2), "g": g}
    _CACHE[key] = out
    return out


def fill(ctx, b2, m2):
    """Fill a points.Ctx object from ctx_free (used by points.Ctx when an S2 point is installed)."""
    from .points import verifier
    V = ctx.V = verifier()
    o = compute(b2, m2)
    ctx.g = o["g"]
    ctx.model_cert = None
    ctx.M = o["M"]
    ctx.qh = o["qh"]
    ctx.a0, ctx.a1, ctx.a2 = o["a"]
    ctx.At, ctx.d0 = o["R"]["At"], o["R"]["d0"]
    ctx.point = (Fraction(b2), Fraction(m2))
    ctx.free = True
    return ctx


def sha_mp(p):
    return hashlib.sha256(json.dumps(p.to_json(), sort_keys=True).encode()).hexdigest()


def structure(b2, m2, compare_pinned=False):
    """B07, B08, B09 at (b2, m2) with the frozen handlers (S3 structure() method, pre-registration v7, section 2.3)."""
    from gen43_trackb.mv import g5_claims as GC
    t0 = time.time()
    out = {"point": {"b2": _fs(b2), "m2": _fs(m2)}}
    cz = certlike(b2, m2, {"zero_blocks": [[0, 4, 4, 12], [8, 12, 0, 8]]})
    v, msg, _ = GC.h_g5_restricted(cz, None)
    out["B07_restricted_zero_blocks"] = [v, msg[:160]]
    v, msg, _ = GC.h_g5_R8(certlike(b2, m2), None)
    out["B08_rank_bound"] = [v, msg[:160]]
    o = compute(b2, m2)
    qh = o["qh"]
    xdeg = max((e[0] for e in qh.t), default=0)
    out["Qhat_x_degree"] = xdeg
    out["Qhat_even_in_x"] = all(e[0] % 2 == 0 for e in qh.t)
    v, msg, _ = GC.h_g5_dispersion(certlike(b2, m2, {"claimed_Qhat": qh.to_json()}), None)
    out["B09_dispersion"] = [v, msg[:200]]
    out["Qhat_sha256"] = sha_mp(qh)
    out["g_sha256"] = sha_mp(o["g"])
    out["g_terms"] = len(o["g"].t)
    if compare_pinned:
        from . import common as C
        from gen43_trackb.mv.mpoly import MPoly
        c36 = C.load_cert("G5-B36-offslice-crossing-tau=1_20-eps-approx-1.7454.json")
        c20 = C.load_cert("G5-B20-crossing-poly-and-disc.json")
        out["Qhat_equals_pinned_B36"] = (MPoly.from_json(c36["objects"]["claimed_Qhat"]) - qh).is_zero()
        out["g_equals_pinned_B20"] = (MPoly.from_json(c20["objects"]["claimed_g"]) - o["g"]).is_zero()
    same = (out["B07_restricted_zero_blocks"][0] == "CERTIFIED" and out["B08_rank_bound"][0] == "CERTIFIED"
            and out["B09_dispersion"][0] == "CERTIFIED" and xdeg == 4 and out["Qhat_even_in_x"])
    out["shape"] = "SAME (B07 block pattern, B08 rank bound, B09 (x^2 - r^2)^4 Qhat with Qhat an even quartic)" if same \
        else "CHANGED"
    out["seconds"] = round(time.time() - t0, 1)
    return out

"""det S0 map for B0 (pre-registration v2 5.4, V3).  REPORT ONLY: context, not a pass criterion, not a claim.

det S0 depends on (eps, mu) only (B04).  At the witness mu^2 = w it is a polynomial d0(theta) in theta = mu*eps with
rational coefficients.  This tool lists its exact real roots (isolating intervals, Sturm), and for each B44
certificate reports, at the selected root theta* of p on the registered interval I:
  the sign of det S0, and the distance (in theta and in eps = theta/mu) to the nearest real root of det S0.
Distances are rigorous interval enclosures; the decimals printed are for reading only.

Usage: python tools_b0/b0_detS0_map.py <folder with the B44 certificates, e.g. outB0/deterministic/certificates_b0>
       [--out b0_detS0_map.json]
"""
import argparse
import json
import os
import sys
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from gen43_trackb.mv import g5 as G                      # noqa: E402
from gen43_trackb.mv import poly as UP                   # noqa: E402
from gen43_trackb_b0 import qitheta as QT                # noqa: E402

WIDTH = Fraction(1, 10 ** 40)


def _q(s):
    return QT.q_from_str(s)


def real_roots(p):
    """Isolating intervals (width <= WIDTH) of the distinct real roots of p, by Sturm counts and bisection."""
    q = UP.squarefree_part(UP.norm(p))
    lc = q[-1]
    B = 1 + max(abs(c / lc) for c in q[:-1])           # Cauchy bound
    out, stack = [], [(-B, B)]
    while stack:
        lo, hi = stack.pop()
        if UP.ev(q, lo) == 0 or UP.ev(q, hi) == 0:
            mid = (lo + hi) / 2 + (hi - lo) / 7        # move off an exact root at an endpoint
            stack += [(lo, mid), (mid, hi)] if UP.ev(q, mid) != 0 else [(lo, (lo + mid) / 2), ((lo + mid) / 2, hi)]
            continue
        n = UP.count_roots_open(q, lo, hi)
        if n == 0:
            continue
        if n == 1:
            r = QT.Root(q, lo, hi)
            while r.exact is None and r.hi - r.lo > WIDTH:
                r.bisect()
            out.append((r.exact, r.exact) if r.exact is not None else (r.lo, r.hi))
            continue
        mid = (lo + hi) / 2
        stack += [(lo, mid), (mid, hi)]
    return sorted(out)


def sqrt_iv(x):
    lo, hi = Fraction(0), max(Fraction(1), x)
    while hi - lo > WIDTH:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid * mid <= x else (lo, mid)
    return lo, hi


def dec(x, n=12):
    return f"{float(x):.{n}g}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("certdir")
    ap.add_argument("--out", default="b0_detS0_map.json")
    a = ap.parse_args()
    certs = []
    for fn in sorted(os.listdir(a.certdir)):
        if fn.endswith(".json"):
            with open(os.path.join(a.certdir, fn), encoding="utf-8") as f:
                c = json.load(f)
            if c.get("claim_type") == "g5_detS0_point" and "-NEG-" not in c["claim_id"]:
                certs.append(c)
    if not certs:
        print("no B44 certificates found")
        return 1
    rows, cache = [], {}
    for c in certs:
        o = c["objects"]
        md, pt, th = o["model"], o["point"], o["theta"]
        w, tau = _q(pt["w"]), _q(pt["tau"])
        key = (md["b1"], md["b2"], md["m2"], pt["w"])
        if key not in cache:
            Mo = G.model("ray", _q(md["b1"]), _q(md["b2"]), _q(md["m2"]))
            re, im = QT.to_theta(Mo.to_ray(Mo.d0_base), w)
            if any(UP.norm(im)):
                print("det S0 has a nonzero imaginary part in theta; map not defined")
                return 1
            cache[key] = (re, real_roots(re))
        d0, roots = cache[key]
        p = QT.qpoly_from_json(th["p"])
        lo, hi = (_q(x) for x in th["interval"])
        r = QT.Root(p, lo, hi)
        while r.exact is None and r.hi - r.lo > WIDTH:
            r.bisect()
        t = r.interval()
        val = QT.iv_poly(d0, t)
        sign = "+" if val.lo > 0 else ("-" if val.hi < 0 else "undecided")
        dists = [(max(t.lo - rh, rl - t.hi, Fraction(0)), max(t.hi - rl, rh - t.lo)) for rl, rh in roots]
        j = min(range(len(dists)), key=lambda i: dists[i][1]) if dists else None
        mlo, mhi = sqrt_iv(w)
        row = {"claim_id": c["claim_id"], "tau": QT.q_to_str(tau), "theta_star_approx": dec(t.lo),
               "eps_star_approx": dec(t.lo / mlo), "sign_detS0_at_theta_star": sign}
        if j is not None:
            dl, dh = dists[j]
            row.update(nearest_root_theta_approx=dec(roots[j][0]), nearest_root_eps_approx=dec(roots[j][0] / mlo),
                       distance_theta_enclosure=[QT.q_to_str(dl), QT.q_to_str(dh)], distance_theta_approx=dec(dl),
                       distance_eps_approx=dec(dl / mhi))
        rows.append(row)
        print(f"tau = {row['tau']:7s} eps* ~ {row['eps_star_approx']:>16s}  sign det S0 = {sign}  "
              f"nearest root eps ~ {row.get('nearest_root_eps_approx')}  distance in eps ~ {row.get('distance_eps_approx')}")
    roots_eps = sorted({dec(r[0] / sqrt_iv(_q(certs[0]['objects']['point']['w']))[0]) for r in next(iter(cache.values()))[1]})
    doc = {"title": "GEN43 B0 det S0 map", "status": "REPORT ONLY - context, not a pass criterion, not a claim",
           "real_roots_eps_approx": roots_eps, "rows": rows}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=1, sort_keys=True)
    print(f"real roots of det S0 in eps (approx): {roots_eps}")
    print(f"REPORT ONLY.  written: {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

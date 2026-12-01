# GEN43 check C7 (NUMERICAL, report only; Claude-written 2026-11-29). Needs mpmath.
"""C7: an independent, numerical test of the Jordan type at the four B36/B0 points, by singular values.

Abalos (arXiv:1707.05011, Conclusions): a perturbed matrix has an l-Jordan block iff it has a singular value of
order O(eps^l).  Here: the singular values of A - (r + delta) I for small delta.  For type J2 + 3J1 at the eigenvalue
r, the four smallest singular values should scale like delta^1 (three of them) and delta^2 (one): the J2 block
gives one singular value ~ delta^2 and one of order 1.  This uses no rank computation and no kernel chart identity
beyond A itself; it is numerical evidence (NUM), 60 digits.
"""
import json, os, sys
import mpmath as mp
import persist_common as pc
from c5_interval_sizes import gp_eval

mp.mp.dps = 60
DELTAS = [mp.mpf(10) ** -k for k in (4, 6, 8)]
CONTROL = "--control" in sys.argv          # shift eps off the crossing: expect exponents 1, 1, 1, 1, 0 (no J2)
CONTROL_SHIFT = mp.mpf("0.001")


def main():
    out = []
    for f in pc.b36_files():
        P = pc.load_point(f)
        At, D0 = P["R"]["At"], P["R"]["d0"]
        mu = mp.sqrt(mp.mpf(P["w"].numerator) / P["w"].denominator)
        P["ae"].refine(pc.Fraction(1, 10 ** 55))
        iv = P["ae"].interval()
        th = (mp.mpf(iv.lo.numerator) / iv.lo.denominator + mp.mpf(iv.hi.numerator) / iv.hi.denominator) / 2
        eps = th / mu + (CONTROL_SHIFT if CONTROL else 0)
        tau = mp.mpf(P["tau"].numerator) / P["tau"].denominator
        d0 = gp_eval(D0, mu, eps, tau).real
        A = mp.matrix(12, 12)
        for i in range(12):
            for j in range(12):
                A[i, j] = gp_eval(At[i][j], mu, eps, tau) / d0
        r = 1 + tau * tau
        svs = []
        for d in DELTAS:
            M = A - (r + d) * mp.eye(12)
            svs.append(sorted([abs(z) for z in mp.svd_c(M, compute_uv=False)]))
        # scaling exponents of the 5 smallest singular values between consecutive deltas
        exps = []
        for k in range(5):
            e1 = mp.log(svs[0][k] / svs[1][k]) / mp.log(DELTAS[0] / DELTAS[1])
            e2 = mp.log(svs[1][k] / svs[2][k]) / mp.log(DELTAS[1] / DELTAS[2])
            exps.append([round(float(e1), 3), round(float(e2), 3)])
        small = [round(e[1]) for e in exps[:4]]
        want = [1, 1, 1, 1] if CONTROL else [1, 1, 1, 2]
        ok = sorted(small) == want and abs(exps[4][1]) < 0.01
        out.append({"point": P["name"], "exponents_5_smallest": exps, "pass_J2_3J1_pattern": ok})
        print(f"{P['name']}: scaling exponents of the 5 smallest singular values {[e[1] for e in exps]}"
              f"  -> {('control as expected (no J2 off the crossing)' if CONTROL else 'J2+3J1 pattern') if ok else 'UNEXPECTED'}")
    if CONTROL:
        print("C7 CONTROL DONE")
        return 0
    with open(os.path.join(pc.HERE, "c7_result.json"), "w", encoding="utf-8") as fh:
        json.dump({"check": "C7 singular-value pencil test (Abalos)", "status": "NUMERICAL, Claude-run",
                   "points": out}, fh, indent=1)
    print("C7 DONE (numerical; expected exponents 1, 1, 1, 2 and then 0)")


if __name__ == "__main__":
    sys.exit(main())

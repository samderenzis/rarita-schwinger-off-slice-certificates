# GEN43 check C10 (NUMERICAL; Claude-written 2026-11-29). SymPy + mpmath.
"""C10: the C9 pencil test (Abalos's singular-value criterion on the full 20 x 16 constrained symbol) away from the
four certified points.

Three parts, all at lambda = 1/sqrt(2), mu = mu_w (the paper's coupling), xi = xi'(tau) = (2 tau, 0, 1 - tau^2, 0),
real characteristic z = r = 1 + tau^2:
  A. ALONG THE CURVES: for each certified point, 6 interior points of its crossing curve g(mu_w, eps, tau) = 0, inside
     the eps-range found by C5 (2 % margin from each end), reached by Newton continuation in eps.
  B. THE PAPER'S OWN WITNESS: eps = 0, tau = 1/10 (xi* proportional to (20/99, 0, 1, 0), r = 101/100 in this
     normalisation).  The paper itself claims nothing beyond its pi'-family of reductions; this asks the
     reduction-independent question there.  (eps = 0 is the slice node found by C3, so the pattern may differ.)
  C. ROBUSTNESS at the four certified points: 100 digits and delta = 1e-8, 1e-10, 1e-12.
  D. CONTROLS: every part-A point with eps moved by +0.001 off its curve, and the paper's witness with tau moved to
     1/10 + 1/1000 (still eps = 0); no exponent 2 is expected at any of them.
For each point the scaling exponents of the 6 smallest singular values of N(r + delta) are reported
(log(s(d1)/s(d2)) / log(d1/d2)).  An exponent 2 is, by Abalos (arXiv:1707.05011), the sign that no hyperbolizer
exists.  NUMERICAL evidence, not a proof; Abalos's rectangular-case theorem has not been checked hypothesis by
hypothesis.
"""
import os, sys, json, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free")); sys.path.insert(0, os.path.join(ROOT, "B1_persistence_checks"))
import mpmath as mp
import sympy as sp
from bhmap_defs import Model as SModel, g3, SP
import persist_common as pc

def blk16(fn):
    Mx = sp.zeros(16, 16)
    for i in SP:
        for k in SP:
            Mx[4 * (i - 1):4 * i, 4 * (k - 1):4 * k] = fn(i, k)
    return Mx

def build():
    m, lam, q = sp.symbols('m lam q', positive=True)
    xi = sp.symbols('x1:5')
    S = SModel(m, lam, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=q)
    S0i = S.S[0].inv()
    E = blk16(lambda i, k: sum((xi[j - 1] * (g3(i, j, k) - g3(0, i, j) * S0i * S.S[k]) for j in SP), sp.zeros(4, 4)))
    return sp.lambdify([m, lam, q] + list(xi), [E, S.MMmat, S.Lsym(list(xi))], modules="mpmath")

def exponents(f, eps, tau, deltas):
    mm = mp.sqrt(mp.mpf(823) / 142944); ll = 1 / mp.sqrt(2); qq = (1 + eps) * ll * mp.sqrt(mp.mpf(2) / 3) * mm
    r = 1 + tau * tau
    Ev, Mv, Lv = [mp.matrix(x.tolist()) for x in f(mm, ll, qq, 2 * tau, 0, 1 - tau * tau, 0)]
    rows = []
    for d in deltas:
        Nm = mp.matrix(20, 16)
        for a in range(16):
            for b in range(16):
                Nm[a, b] = Ev[a, b] - (r + d) * Mv[a, b]
        for a in range(4):
            for b in range(16):
                Nm[16 + a, b] = Lv[a, b]
        rows.append(sorted([abs(z) for z in mp.svd_c(Nm, compute_uv=False)]))
    k = len(deltas) - 2
    return [round(float(mp.log(rows[k][j] / rows[k + 1][j]) / mp.log(deltas[k] / deltas[k + 1])), 3) for j in range(6)]

def mp_eval(mpoly, mu, eps, tau):
    s = mp.mpf(0)
    for e, c in mpoly.t.items():
        if e[0]:
            continue
        s += mp.mpf(c.numerator) / c.denominator * mu ** e[1] * eps ** e[2] * tau ** e[3]
    return s

def newton(g, gt, mu, eps, tau):
    for _ in range(80):
        dt = mp_eval(g, mu, eps, tau) / mp_eval(gt, mu, eps, tau)
        tau -= dt
        if abs(dt) < mp.mpf(10) ** -45:
            return tau
    raise RuntimeError("Newton failed")

def walk(g, gt, mu, eps0, tau0, eps1, step=mp.mpf("0.01")):
    eps, tau = eps0, tau0
    n = max(1, int(abs(eps1 - eps0) / step) + 1)
    for i in range(1, n + 1):
        e = eps0 + (eps1 - eps0) * i / n
        t = newton(g, gt, mu, e, tau)
        if abs(t - tau) > mp.mpf("0.05"):
            raise RuntimeError("continuation jumped branch")
        eps, tau = e, t
    return tau

def main():
    t0 = time.time()
    mp.mp.dps = 60
    f = build()
    g = pc.b20_g(); gt = g.deriv(3)
    mu = mp.sqrt(mp.mpf(823) / 47648)
    c5 = {p["point"]: p for p in json.load(open(os.path.join(ROOT, "B1_persistence_checks", "c5_result.json")))["points"]}
    D = (mp.mpf(10) ** -4, mp.mpf(10) ** -6, mp.mpf(10) ** -8)
    out = {"check": "C10 pencil test along the curves, at the paper's witness, and robustness", "status": "NUMERICAL, Claude-run",
           "A_curves": [], "B_paper_witness": None, "C_robustness": []}
    print("PART A: along the crossing curves (6 interior points each, inside the C5 eps-range)")
    for fpath in pc.b36_files():
        P = pc.load_point(fpath)
        name = P["name"]; lo, hi = c5[name]["eps_range_NUM"]
        th = pc.theta_float(P); eps_i = mp.mpf(th.numerator) / th.denominator / mu
        tau_i = mp.mpf(P["tau"].numerator) / P["tau"].denominator
        tau_i = newton(g, gt, mu, eps_i, tau_i)
        span = hi - lo; targets = [mp.mpf(lo) + span * (mp.mpf("0.02") + mp.mpf("0.96") * k / 5) for k in range(6)]
        for e in targets:
            t = walk(g, gt, mu, eps_i, tau_i, e)
            ex = exponents(f, e, t, D)
            ok = ex[0] > 1.9 and all(0.9 < x < 1.1 for x in ex[1:4])
            out["A_curves"].append({"from_point": name, "eps": float(e), "tau": float(t), "exponents_6_smallest": ex, "pattern_2_1_1_1": ok})
            print(f"  {name[:40]:40s} eps={float(e):9.5f} tau={float(t):+.6f}  exps={ex}  {'2,1,1,1' if ok else 'DIFFERENT'}")
    nA = sum(1 for x in out["A_curves"] if x["pattern_2_1_1_1"])
    print(f"PART A: {nA}/{len(out['A_curves'])} curve points show the 2,1,1,1 pattern")
    print("PART B: the paper's own witness (eps = 0, tau = 1/10)")
    exB = exponents(f, mp.mpf(0), mp.mpf(1) / 10, D)
    exB2 = exponents(f, mp.mpf(0), mp.mpf(1) / 10, (mp.mpf(10) ** -8, mp.mpf(10) ** -10, mp.mpf(10) ** -12))
    out["B_paper_witness"] = {"eps": 0, "tau": "1/10", "exponents_delta_1e-6_1e-8": exB, "exponents_delta_1e-10_1e-12": exB2}
    print(f"  exponents (delta 1e-6/1e-8):   {exB}\n  exponents (delta 1e-10/1e-12): {exB2}")
    print("PART C: robustness at the four points, 100 digits, delta = 1e-8, 1e-10, 1e-12")
    mp.mp.dps = 100
    for fpath in pc.b36_files():
        P = pc.load_point(fpath)
        P["ae"].refine(pc.Fraction(1, 10 ** 95)); iv = P["ae"].interval()
        th = (mp.mpf(iv.lo.numerator) / iv.lo.denominator + mp.mpf(iv.hi.numerator) / iv.hi.denominator) / 2
        t = mp.mpf(P["tau"].numerator) / P["tau"].denominator
        ex = exponents(f, th / mu, t, (mp.mpf(10) ** -8, mp.mpf(10) ** -10, mp.mpf(10) ** -12))
        out["C_robustness"].append({"point": P["name"], "exponents_6_smallest": ex})
        print(f"  {P['name'][:40]:40s} exps={ex}")
    print("PART D: controls off the crossing (no exponent 2 expected)")
    mp.mp.dps = 60
    out["D_controls"] = []
    for x in out["A_curves"]:
        ex = exponents(f, mp.mpf(x["eps"]) + mp.mpf("0.001"), mp.mpf(x["tau"]), D)
        out["D_controls"].append({"eps": x["eps"] + 0.001, "tau": x["tau"], "exponents_6_smallest": ex})
    exD = exponents(f, mp.mpf(0), mp.mpf(1) / 10 + mp.mpf(1) / 1000, D)
    out["D_controls"].append({"eps": 0, "tau": "1/10 + 1/1000", "exponents_6_smallest": exD})
    nD2 = sum(1 for x in out["D_controls"] if x["exponents_6_smallest"][0] > 1.5)
    print(f"  {len(out['D_controls']) - 1} curve controls + paper-witness control; largest leading exponent "
          f"{max(x['exponents_6_smallest'][0] for x in out['D_controls'])}; controls with an exponent 2: {nD2}")
    print(f"  paper-witness control exps={exD}")
    out["seconds"] = round(time.time() - t0, 1)
    json.dump(out, open(os.path.join(HERE, "c10_result.json"), "w"), indent=1)
    print(f"C10 DONE in {out['seconds']} s (numerical)")

if __name__ == "__main__":
    main()

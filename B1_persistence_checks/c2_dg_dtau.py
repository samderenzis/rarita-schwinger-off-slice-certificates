# GEN43 persistence check C2 (exploratory; Claude-written 2026-11-29). Standard library + verifier code only.
"""C2: exact sign of dg/dtau at each of the four B36/B0 points P_i (Corollary C: open intervals of charges).

g(mu, eps, tau) = Qhat(x = r), r = 1 + tau^2, is rebuilt here from the verifier-checked Qhat (B09) and compared
with the certified crossing polynomial of B20.  At each P_i the script certifies, exactly (AEVAL):
  (a) g = 0 (P_i is a crossing);
  (b) dQhat/dx (r) != 0 (r is a simple root of Qhat, so the algebraic multiplicity of r is exactly 5 by B09);
  (c) the sign of dg/dtau (fixed mu, eps) -- nonzero means the implicit function theorem applies in tau;
  (d) for information, the sign of mu * dg/deps (fixed mu, tau); mu > 0, so it has the sign of dg/deps.
All quantities are polynomials in theta = mu*eps after mu^2 = w (parity B15), as in the verifier's B36 handler.
"""
import json
import os
import sys
import time

import persist_common as pc

OUT = os.path.join(pc.HERE, "c2_result.json")
SGN = {1: "+", -1: "-", 0: "0"}


def main():
    t_start = time.time()
    g20 = pc.b20_g()
    results, ok_all, g_matches = [], True, None
    for f in pc.b36_files():
        P = pc.load_point(f)
        ae = P["ae"]
        g = pc.g_from_qhat(P["qh"])
        if g_matches is None:
            g_matches = (g - g20).is_zero()
        a0, a1, a2 = pc._y_coeffs(P["qh"])
        r = pc.r_poly()
        h = a2 * r * r * pc.MPoly.const(4, 2) + a1                 # dQhat/dx(r) = 2 r h
        gt = g.deriv(3)
        mu = pc.mp_var(1)
        ge = mu * g.deriv(2)
        s_g = ae.sign(pc.theta_poly(g, P))
        s_h = ae.sign(pc.theta_poly(h, P))
        s_t = ae.sign(pc.theta_poly(gt, P))
        s_e = ae.sign(pc.theta_poly(ge, P))
        ok = s_g == 0 and s_h != 0 and s_t != 0
        ok_all &= ok
        rec = {"point": P["name"], "tau": str(P["tau"]), "g_zero": s_g == 0, "simple_root_of_Qhat": s_h != 0,
               "sign_dg_dtau": SGN[s_t], "sign_dg_deps": SGN[s_e], "pass": ok}
        results.append(rec)
        print(f"{P['name']}: g=0 {s_g == 0}  simple root {s_h != 0}  sign dg/dtau {SGN[s_t]}  "
              f"sign dg/deps {SGN[s_e]}  -> {'PASS' if ok else 'FAIL'}")
    ok_all &= bool(g_matches)
    print(f"g rebuilt from Qhat equals the certified B20 g: {g_matches}")
    out = {"check": "C2 sign of dg/dtau at the four points", "status": "EXPLORATORY (Claude-run)",
           "g_equals_B20": g_matches, "points": results, "all_pass": ok_all,
           "seconds": round(time.time() - t_start, 1)}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print("C2 ALL PASS" if ok_all else "C2 FAILED")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())

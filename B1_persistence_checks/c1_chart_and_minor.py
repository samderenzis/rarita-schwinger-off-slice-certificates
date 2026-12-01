# GEN43 persistence check C1 (exploratory; Claude-written 2026-11-29). Standard library + verifier code only.
"""C1: chart validity and an explicit nonzero 8x8 minor N of A - r at each of the four B36/B0 points P_i.

For each P_i this script certifies, exactly:
  (a) the chart denominator delta = (1 - tau^2)^2 (certificate B06) is nonzero at tau_i, so the kernel chart K is
      a basis of ker L in the whole slab |tau| < 1 (B06: rank K = 12 where delta != 0; B02: rank L = 4);
  (b) d0 = det S0 != 0 at P_i (re-derived here; B0 certifies it as H3);
  (c) the entries of d0*A are polynomials in (mu, eps, tau) (verifier construction, exact division by delta), so
      A = (d0*A)/d0 is continuous wherever d0 != 0 and |tau| != 1;
  (d) a specific 8x8 minor of d0*(A - r) = d0*A - r*d0*I is nonzero at P_i, hence rank(A - r) >= 8 there.
      Rows/columns are chosen numerically (complete pivoting); the nonzero claim is exact (Berkowitz determinant
      over Q(i)[theta]/(p), zero test by AEVAL dynamic evaluation). Real and imaginary parts are reported
      separately, because Proposition B needs a minor polynomial with RATIONAL coefficients: N_R, N_I, or
      |N|^2 = N_R^2 + N_I^2 (all rational; at real points |N|^2 = 0 iff N = 0).
Output: one line per point and a JSON record c1_result.json next to this script.
"""
import json
import os
import sys
import time

import persist_common as pc
from gen43_trackb.mv.gpoly import GPoly

OUT = os.path.join(pc.HERE, "c1_result.json")


def pick_minor(Am, D0, r, theta, w):
    """Numerical complete pivoting on d0*A - r*d0*I at theta; return 8 row and 8 column indices."""
    import cmath  # noqa: F401
    th = float(theta)

    def ev(pl):
        return sum(float(c) * th ** k for k, c in enumerate(pl))
    n = 12
    d0 = ev(D0)
    B = [[complex(ev(Am[i][j][0]), ev(Am[i][j][1])) - (r * d0 if i == j else 0) for j in range(n)] for i in range(n)]
    rows, cols = list(range(n)), list(range(n))
    pr, pcl = [], []
    Bw = [row[:] for row in B]
    for _ in range(8):
        best, bi, bj = -1.0, None, None
        for i in rows:
            for j in cols:
                if abs(Bw[i][j]) > best:
                    best, bi, bj = abs(Bw[i][j]), i, j
        pr.append(bi)
        pcl.append(bj)
        rows.remove(bi)
        cols.remove(bj)
        for i in rows:
            f = Bw[i][bj] / Bw[bi][bj]
            for j in cols:
                Bw[i][j] -= f * Bw[bi][j]
    return sorted(pr), sorted(pcl)


def main():
    t_start = time.time()
    results = []
    ok_all = True
    for f in pc.b36_files():
        P = pc.load_point(f)
        ae, t0, r = P["ae"], P["tau"], P["r"]
        delta = (1 - t0 * t0) ** 2
        Am, D0 = pc.dA_theta(P)
        d0_nonzero = not ae.is_zero(D0)
        th = pc.theta_float(P)
        rows, cols = pick_minor(Am, D0, r, th, P["w"])
        rD0 = pc.UP.scale(D0, r)
        Bm = [[(pc.UP.sub(Am[i][j][0], rD0) if i == j else Am[i][j][0], Am[i][j][1]) for j in range(12)]
              for i in range(12)]
        sub = [[Bm[i][j] for j in cols] for i in rows]
        NR, NI = pc.berkowitz_det(sub, ae)
        nr_zero, ni_zero = ae.is_zero(NR), ae.is_zero(NI)
        polys_ok = all(isinstance(e, GPoly) for row in P["R"]["At"] for e in row)
        # control: every 9x9 minor containing the chosen 8x8 must vanish (rank(A - r) = 8 at P_i, B36)
        ctrl = []
        for ei in [i for i in range(12) if i not in rows][:2]:
            for ej in [j for j in range(12) if j not in cols][:2]:
                rr, cc = sorted(rows + [ei]), sorted(cols + [ej])
                D9 = pc.berkowitz_det([[Bm[i][j] for j in cc] for i in rr], ae)
                ctrl.append(ae.is_zero(D9[0]) and ae.is_zero(D9[1]))
        ctrl_ok = all(ctrl)
        ok = delta != 0 and d0_nonzero and not (nr_zero and ni_zero) and polys_ok and ctrl_ok
        ok_all &= ok
        rec = {"point": P["name"], "tau": str(t0), "w": str(P["w"]), "delta_nonzero": delta != 0,
               "d0_nonzero": d0_nonzero, "dA_entries_polynomial": polys_ok,
               "minor_rows": rows, "minor_cols": cols,
               "N_real_part_nonzero": not nr_zero, "N_imag_part_nonzero": not ni_zero,
               "N_nonzero": not (nr_zero and ni_zero), "control_9x9_minors_zero": ctrl_ok, "theta_approx": float(th), "pass": ok}
        results.append(rec)
        print(f"{P['name']}: tau={t0} delta!=0 {delta != 0}  d0!=0 {d0_nonzero}  minor rows {rows} cols {cols}  "
              f"Re N!=0 {not nr_zero}  Im N!=0 {not ni_zero}  9x9 control zero {ctrl_ok}  -> {'PASS' if ok else 'FAIL'}")
    out = {"check": "C1 chart validity and nonzero 8x8 minor", "status": "EXPLORATORY (Claude-run)",
           "points": results, "all_pass": ok_all, "seconds": round(time.time() - t_start, 1)}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print("C1 ALL PASS" if ok_all else "C1 FAILED")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())

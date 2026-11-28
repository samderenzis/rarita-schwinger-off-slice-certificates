"""Planted-bug check for Stage B (supplementary; not a mathematical proof).

Plants one bug at a time in a temporary copy of gen43_trackb/, runs the Stage B verify-only pipeline
(shipped certificates, standard library only) and reports whether the run stopped reporting ALL PASS.

Usage, from the folder containing gen43_trackb/ and tools/:
    python tools/planted_bug_check_b.py --zip ZIP --owner-zip-digest HEX
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(os.path.dirname(HERE), "gen43_trackb")

# (name, file, old, new). Transcription mutants (T) change the G-5 model inside M-V; check mutants (C)
# weaken a verification step. Expected detector noted for the report.
MUTANTS = [
 ("T lam*c1 = i lt/8 instead of i lt/16", "mv/g5.py", "lamc1 = lt.scale(Fraction(1, 16))", "lamc1 = lt.scale(Fraction(1, 8))"),
 ("T q = (1+eps) lt m/2 instead of /3", "mv/g5.py", "q = q.scale(Fraction(1, 3))", "q = q.scale(Fraction(1, 2))"),
 ("T Ein sign flipped", "mv/g5.py", "Ein = [-(self.b1 ** 2 + self.b2 ** 2)", "Ein = [(self.b1 ** 2 + self.b2 ** 2)"),
 ("T X uses Gl Fs - Fs Gl/3 (order swapped)", "mv/g5.py", "W = _cadd(_cm(Fs, Gl[a]), _cs(_cm(Gl[a], Fs), _c(Fraction(-1, 3))))",
  "W = _cadd(_cm(Gl[a], Fs), _cs(_cm(Fs, Gl[a]), _c(Fraction(-1, 3))))"),
 ("T Bnum adj(S0) S^k term sign flipped", "mv/g5.py", "term = madd(madd(t1, t2, (Fraction(-1), F0)), t3)", "term = madd(madd(t1, t2), t3)"),
 ("T Bnum pi' term dropped", "mv/g5.py", "term = madd(madd(t1, t2, (Fraction(-1), F0)), t3)", "term = madd(t1, t2, (Fraction(-1), F0))"),
 ("T F_34 = b1 instead of b2", "mv/g5.py", "F[1][2], F[2][1], F[3][4], F[4][3] = self.b1, -self.b1, self.b2, -self.b2",
  "F[1][2], F[2][1], F[3][4], F[4][3] = self.b1, -self.b1, self.b1, -self.b1"),
 ("T Gamma^4 built from sigma1", "mv/g5.py", "_kr(S1m, S3m), _kr(S2m, S0m)]", "_kr(S1m, S3m), _kr(S1m, S0m)]"),
 ("T eta_00 = +1", "mv/g5.py", "ETA = [-1, 1, 1, 1, 1]", "ETA = [1, 1, 1, 1, 1]"),
 ("T M uses Gamma^{a0k} (code Mmat sign)", "mv/g5.py", "return [[g3c(0, i // 4 + 1, j // 4 + 1)", "return [[g3c(i // 4 + 1, 0, j // 4 + 1)"),
 ("T S^rho q-term coefficient i q instead of i q/2", "mv/g5.py", "iq2 = q.scale(I1).scale(Fraction(1, 2))", "iq2 = q.scale(I1)"),
 ("T chart K top block sign flipped", "mv/g5_claims.py", "top = mscale(mmul(L1, L234), Fraction(-1))", "top = mmul(L1, L234)"),
 ("C LLdag comparison skipped", "mv/g5_claims.py", "    ok = _eqmat(LLd, want)\n", "    ok = True\n"),
 ("C reduction comparison skipped", "mv/g5_claims.py", "    ok = _eqmat(lhs, rhs)\n    comp = {\"L\"", "    ok = True\n    comp = {\"L\""),
 ("C detS0 factorization not compared", "mv/g5_claims.py", "    if not (d2 - _product(fs, 2, _F(o[\"claimed_constant\"]))).is_zero():",
  "    if False:"),
 ("C detS0 box: factor sign not required", "mv/g5_claims.py", "        if st != \"PROVEN\":\n            return \"INCONCLUSIVE\"",
  "        if False:\n            return \"INCONCLUSIVE\""),
 ("C zero-block check skipped", "mv/g5_claims.py", "                if not At[i][j].is_zero():\n                    return False, b",
  "                if False:\n                    return False, b"),
 ("C R8 uses 4x4 minors (vacuous)", "mv/g5_claims.py", "for Rr, Cc, val in G.minors(Mk, 3):", "for Rr, Cc, val in G.minors(Mk, 4):"),
 ("C dispersion middle block not compared", "mv/g5_claims.py", "    if not (out[\"block1\"] - D * D * D * _g(qh)).is_zero():", "    if False:"),
 ("C frozen lc comparison skipped", "mv/g5_claims.py", "    lc_ok = (d0w - _product(fz, 4, kconst)).is_zero()", "    lc_ok = True"),
 ("C frozen double-root check skipped", "mv/g5_claims.py", "    if q0 != 0 or q1 != 0 or q2 == 0:", "    if False:"),
 ("C dependence claims ignored", "mv/g5_claims.py", "    cl = c[\"objects\"].get(\"claimed_dependence\")\n    if cl is None:\n        return",
  "    cl = None\n    if cl is None:\n        return"),
 ("C input hash mismatch ignored", "mv/verifier.py", "            if verified_inputs[k] != v:", "            if False:"),
 ("C G-5 unbound claim not lowered", "mv/verifier.py", "    if system == \"G-5\" and status != \"VERIFIED against M0 record\" and verdict == \"CERTIFIED\":",
  "    if False:"),
 ("C QQI allowed for any claim", "mv/verifier.py", "        if is_g5 != (rep.type == \"QQI\"):", "        if False:"),
 ("C ray branch not required", "mv/g5_claims.py", "        if br != \"lam=+sqrt(lam2) > 0 <=> mu > 0\":", "        if False:"),
 ("C owner zip digest not compared", "stageb/bundle_m0.py", "    if got != d:\n", "    if False:\n"),
 ("C M0 manifest name match (not fullmatch)", "m0_provenance.py", "MANIFEST_NAME_RE.fullmatch(manifest_name)", "MANIFEST_NAME_RE.match(manifest_name)"),
 ("C B2 chart cover positivity skipped", "mv/g5_claims.py", "    if len(coeffs) != 4 or any(cv <= 0 for cv in coeffs.values()):", "    if False:"),
 ("C B2 chart-2 delta factors not compared", "mv/g5_claims.py", "    if any(not (f - one_tau2).is_zero() for f in fs):", "    if False:"),
 ("C B2 rotation P identity not compared", "mv/g5_claims.py", "        if not _eqmat(mmul(BR, Sh), mscale(mmul(Sh, B0), s2)):", "        if False:"),
 ("C B2 rotation spinor sign ignored", "mv/g5_claims.py", "        sg = (Fraction(-1), F0) if sgn == \"-\" else None\n        sp_ = None if sgn == \"-\" else (Fraction(-1), F0)",
  "        sg = (Fraction(-1), F0)\n        sp_ = None"),
 ("T B2 chart builder uses +L_k L_rest", "mv/g5.py", "    top = mscale(mmul(Lk, Lrest), Fraction(-1))", "    top = mmul(Lk, Lrest)"),
 ("C B3 parity witness not compared", "mv/g5_claims_b3.py", "    if v1 == v2:\n        return \"REFUTED\", \"the claimed witness", "    if False:\n        return \"REFUTED\", \"the claimed witness"),
 ("C B3 B07z zero blocks not checked", "mv/g5_claims_b3.py", "    ok, blk = _zero_blocks(R[\"At\"], c[\"objects\"].get(\"zero_blocks\"))\n    if not ok:\n        return \"REFUTED\", f\"claimed zero block {blk} has a nonzero entry\", {}\n    if c", "    ok, blk = True, None\n    if not ok:\n        return \"REFUTED\", f\"claimed zero block {blk} has a nonzero entry\", {}\n    if c"),
 ("C B3 slice multiplicity not compared", "mv/g5_claims_b3.py", "    if q != want:", "    if False:"),
 ("C B3 endpoint cross-chart not compared", "mv/g5_claims_b3.py", "    if not (detX - D * D * D * _g(q1)).is_zero():", "    if False:"),
 ("C B3 crossing polynomial not compared", "mv/g5_claims_b3.py", "    if not (g - gc).is_zero():", "    if False:"),
 ("C B3 critical root not checked", "mv/g5_claims_b3.py", "    if D0.ev([0, 0, nu_c, 0]) != 0:", "    if False:"),
 ("C B3 rank sequence not compared", "mv/g5_claims_b3.py", "    if claimed is not None and claimed != rho:", "    if False:"),
 ("C B3 chain relation not checked", "mv/g5_claims_b3.py", "        if mv(B, v2) != v1:", "        if False:"),
 ("T B3 QSQRT sign rule inverted", "mv/g5_claims_b3.py", "    return (1 if a > 0 else -1) if lhs > rhs else (1 if b > 0 else -1)", "    return (1 if b > 0 else -1) if lhs > rhs else (1 if a > 0 else -1)"),
 ("C B3 root class not compared", "mv/g5_claims_b3.py", "    if claimed is not None and claimed != cls:", "    if False:"),
 ("C B3 S0 entries not compared", "mv/g5_claims_b3.py", "        if not (im - fs[perm[k]] * cs[k]).is_zero():", "        if False:"),
 ("C B3 spectral parity not compared", "mv/g5_claims_b3.py", "    if o.get(\"claimed_even_eps\") is not None and o[\"claimed_even_eps\"] != ee:", "    if False:"),
 ("C B3 C1 square not compared", "mv/g5_claims_b3.py", "    if not _eqmat(mmul(C, C), want):", "    if False:"),
 ("C B3 homogeneity not compared", "mv/g5_claims_b3.py", "    if not _eqmat(M.Bnum(tv), mscale(M.Bnum(v), t)):", "    if False:"),
 ("C B4 threshold divisibility not checked", "mv/g5_claims_b4.py", "    if UP.rem(G, q) != UP.norm([]):", "    if False:"),
 ("C B4 threshold interval not checked", "mv/g5_claims_b4.py", "    if UP.ev(q, a) == 0 or UP.ev(q, b) == 0 or UP.count_roots_open(q, a, b) != 1:", "    if False:"),
 ("C B4 window root count not compared", "mv/g5_claims_b4.py", "        if total != len(ivs):", "        if False:"),
 ("C B4 window isolation not checked", "mv/g5_claims_b4.py", "            if not 0 < lo < hi or UP.ev(sf, lo) == 0 or UP.ev(sf, hi) == 0 or UP.count_roots_open(sf, lo, hi) != 1:", "            if False:"),
 ("C B4 real-roots box accepts unproven", "mv/g5_claims_b4.py", "        if st != \"PROVEN\":\n            return \"INCONCLUSIVE\", f\"{name} not proven", "        if False:\n            return \"INCONCLUSIVE\", f\"{name} not proven"),
 ("C B4 real-roots box ignores d0 sign", "mv/g5_claims_b4.py", "(\"s d0 > 0\", three(a2) * s), ", ""),
 ("C B4 double-root y0 not checked", "mv/g5_claims_b4.py", "    if A2 == 0 or A1 != -2 * A2 * y0 or A0 != A2 * y0 * y0:", "    if A2 == 0:"),
 ("C B4 double-root ranks not compared", "mv/g5_claims_b4.py", "    if o.get(\"claimed_ranks\") is not None and o[\"claimed_ranks\"] != rho:\n        return \"REFUTED\", f\"rank sequence of (A^2", "    if False:\n        return \"REFUTED\", f\"rank sequence of (A^2"),
 ("C B4 full-P ranks not compared", "mv/g5_claims_b4.py", "    if o.get(\"claimed_ranks\") is not None and o[\"claimed_ranks\"] != rho:\n        return \"REFUTED\", f\"rank sequence of (P", "    if False:\n        return \"REFUTED\", f\"rank sequence of (P"),
 ("T B4 full-P uses r = tau^2", "mv/g5_claims_b4.py", "    r = 1 + t0 * t0\n    n = 16", "    r = t0 * t0\n    n = 16"),
 ('C B5 theta exponent mapping (a + b)', "mv/g5_claims_b5.py", 'f = w ** ((a - b) // 2) * t0 ** t', 'f = w ** ((a + b) // 2) * t0 ** t'),
 ('C B5 realification sign dropped', "mv/g5_claims_b5.py", 'big[i][j + m] = UP.neg(im)', 'big[i][j + m] = im'),
 ('C B5 rank not halved', "mv/g5_claims_b5.py", '        return r2 // 2', '        return r2 - r2 // 2 - (r2 > 14)'),
 ('C B5 require_crossing ignored', "mv/g5_claims_b5.py", '        if o.get("require_crossing") and not is_cross:', '        if False:'),
 ('C B5 simple-root check skipped', "mv/g5_claims_b5.py", '        if o.get("require_crossing") and not simple:', '        if False:'),
 ('C B5 A2_minus_y0 check skipped', "mv/g5_claims_b5.py", '        if not ae.is_zero(UP.add(A1, UP.scale(A2, 2 * y0))) or not ae.is_zero(UP.sub(A0, UP.scale(A2, y0 * y0))):', '        if False:'),
 ('C B5 theta ranks not compared', "mv/g5_claims_b5.py", '    if o.get("claimed_ranks") is not None and o["claimed_ranks"] != rho:\n        return "REFUTED", f"rank sequence is {rho}, not the claim"', '    if False:\n        return "REFUTED", f"rank sequence is {rho}, not the claim"'),
 ('T B5 crossing shift r^2', "mv/g5_claims_b5.py", '        shift = r\n', '        shift = r2\n'),
 ('C B5 S^2 check skipped', "mv/g5_claims_b5.py", '    if not (D0 - S * S * cst).is_zero():', '    if False:'),
 ('C B5 c > 0 check skipped', "mv/g5_claims_b5.py", '    if cst <= 0:', '    if False:'),
 ('C B5 R > 0 check skipped', "mv/g5_claims_b5.py", '("R > 0", three(R)), ', ''),
 ('C B5 sq-box accepts unproven', "mv/g5_claims_b5.py", '        if st != "PROVEN":\n            return "INCONCLUSIVE", f"{name} not proven on the whole box at max_depth', '        if False:\n            return "INCONCLUSIVE", f"{name} not proven on the whole box at max_depth'),
 ('C B6 a0 square identity not checked', "mv/g5_claims_b6.py", '    if not (a0 - q * q * c0).is_zero():', '    if False:'),
 ('C B6 c0 > 0 not checked', "mv/g5_claims_b6.py", '    if c0 <= 0:\n        raise G5Error("ERROR", "claimed_c0', '    if False:\n        raise G5Error("ERROR", "claimed_c0'),
 ('C B6 d0 sign requirement dropped', "mv/g5_claims_b6.py", '    if type(o.get("d0_sign")) is not int or o.get("d0_sign") != 1:', '    if False:'),
 ('C B6 S^2 identity not checked', "mv/g5_claims_b6.py", '        if not (D0 - S * S * cst).is_zero():', '        if False:'),
 ('C B6 plain D > 0 not proven', "mv/g5_claims_b6.py", '        dchecks = [("D > 0", _three(D))]', '        dchecks = []'),
 ('C B6 R > 0 not proven', "mv/g5_claims_b6.py", '        dchecks = [("R > 0", _three(R))]', '        dchecks = []'),
 ('C B6 d0 > 0 not proven', "mv/g5_claims_b6.py", 'dchecks + [("d0 > 0", _three(a2)), ', 'dchecks + ['),
 ('C B6 -a1 > 0 not proven', "mv/g5_claims_b6.py", ', ("-a1 > 0", _three(a1) * (-1))]', ']'),
 ('C B6 box accepts unproven', "mv/g5_claims_b6.py", '        if st != "PROVEN":\n            return "INCONCLUSIVE", f"{name} not proven on the whole box at max_depth', '        if False:\n            return "INCONCLUSIVE", f"{name} not proven on the whole box at max_depth'),
 ('C B6 zero-speed a0 = 0 not checked', "mv/g5_claims_b6.py", '    if not ae.is_zero(A0):', '    if False:'),
 ('C B6 zero-speed a1 != 0 not checked', "mv/g5_claims_b6.py", '    if ae.is_zero(A1):', '    if False:'),
 ('C B6 zero-speed ranks not compared', "mv/g5_claims_b6.py", '    if o.get("claimed_ranks") is not None and o["claimed_ranks"] != rho:', '    if False:'),
 ('T B6 zero-speed ranks of A^k start at A^2', "mv/g5_claims_b6.py", '    Pw = Am\n', '    Pw = cm.mul(Am, Am)\n'),
 ('C B6 M0 raw zip name (orig_filename) not checked', "stageb/bundle_m0.py", '        why = _check_member_name(info.filename) or _check_member_name(getattr(info, "orig_filename", info.filename))', '        why = _check_member_name(info.filename)'),
 ('C B6 claimed flip-invariance of d0*A not compared', 'mv/g5_claims.py', '    if claims.get("invariant_mu_eps_flip") is not None and claims["invariant_mu_eps_flip"] != inv_flip:', '    if False:'),
 ('C B6 claimed Qhat dependence not compared', 'mv/g5_claims.py', '    if cl is not None and sorted(cl.get("Qhat", [])) != comp["Qhat"]:', '    if False:'),
 ('C B6 chart-2 delta factor product not compared', 'mv/g5_claims.py', '    if not (M.to_ray(delta).re() - _product(fs, 4, 1)).is_zero() or not M.to_ray(delta).im().is_zero():', '    if False:'),
 ('C B6 critical-mu0 product not compared', 'mv/g5_claims_b3.py', '    if not fs or not (D0 - _product(fs, 4, _F(o["claimed_constant_mu0"]))).is_zero():', '    if not fs:'),
 ('C B6 Jordan chain v1 = 0 accepted', 'mv/g5_claims_b3.py', '        if all(z == (F0, F0) for z in v1):', '        if False:'),
 ('C B6 claimed evenness in mu not compared', 'mv/g5_claims_b3.py', '    if o.get("claimed_even_mu") is not None and o["claimed_even_mu"] != em:', '    if False:'),
 ('C B6 unknown handler verdict passed through', 'mv/verifier.py', '    if verdict not in _VERDICTS:  # B6.2', '    if False:  # B6.2'),
 ('C B6 downstream inequality not enforced', 'mv/verifier.py', '        if not ops[q["op"]](v, F(q["value"])):', '        if False:'),
 ('T B6 interval product drops cross terms', 'mv/interval.py', '        ps = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)', '        ps = (self.lo * o.lo, self.hi * o.hi)'),
 ('T B6 box proof uses the largest Bernstein coefficient (unsound)', 'mv/boxcheck.py', '        mn = min(coeffs.values())', '        mn = max(coeffs.values())'),
 # B6.6 (review items C4-1, P2-4, P2-8)
 ('C B6 verify() certifies with unchecked dependencies', 'mv/verifier.py', '    if r["verdict"] == "CERTIFIED" and isinstance(deps, list) and deps:', '    if False:'),
 ('C B6 polynomial/box dimension mismatch accepted', 'mv/boxcheck.py', '    if p.n != len(box):   # B6.6', '    if False:   # B6.6'),
 ('C B6 rank sequence accepts a non-square matrix', 'mv/g5_claims_b6.py', '    if len(Am) != n or any(len(row) != n for row in Am):   # B6.6 (P2-8)', '    if False:   # B6.6 (P2-8)'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    ap.add_argument("--owner-zip-digest", required=True)
    ap.add_argument("--only", help="run only mutants whose name contains this text")
    ap.add_argument("--untagged", action="store_true", help="run only the B1 mutants (names without a B2-B6 tag)")
    ap.add_argument("--shard", help="k/n: run only every n-th selected mutant starting at k (0-based)")
    a = ap.parse_args()
    caught = 0
    rows = []
    todo = [m for m in MUTANTS if not a.only or a.only in m[0]]
    if a.untagged:
        todo = [m for m in todo if not any(f" B{k} " in m[0] for k in range(2, 7))]
    if a.shard:
        k, n = (int(z) for z in a.shard.split("/"))
        todo = todo[k::n]
    for name, rel, old, new in todo:
        tmp = tempfile.mkdtemp(prefix="gen43_mutB_")
        try:
            dst = os.path.join(tmp, "gen43_trackb")
            shutil.copytree(PKG, dst, ignore=shutil.ignore_patterns("__pycache__"))
            p = os.path.join(dst, rel)
            with open(p, "r", encoding="utf-8") as f:
                s = f.read()
            if s.count(old) != 1:
                rows.append((name, "MUTATION NOT APPLIED"))
                continue
            with open(p, "w", encoding="utf-8") as f:
                f.write(s.replace(old, new))
            r = subprocess.run([sys.executable, "-m", "gen43_trackb", "stageb", "--zip", os.path.abspath(a.zip),
                                "--owner-zip-digest", a.owner_zip_digest, "--out", os.path.join(tmp, "out")],
                               cwd=tmp, capture_output=True, text=True, timeout=1800)
            how = "pipeline"
            hit = "STAGE B CHECKS ALL PASS" not in r.stdout
            if not hit:  # a check the pipeline cannot exercise may still be covered by the B1 unit tests
                u = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "gen43_trackb/tests", "-t", ".", "-p", "test_stage_b*.py"],
                                   cwd=tmp, capture_output=True, text=True, timeout=600)
                hit = u.returncode != 0
                how = "unit tests"
            caught += hit
            rows.append((name, ("CAUGHT by " + how) if hit else "NOT CAUGHT"))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    for name, st in rows:
        print(f"  {st:22s} {name}")
    print(f"{caught}/{len(todo)} planted bugs caught")
    return 0 if caught == len(todo) else 1


if __name__ == "__main__":
    sys.exit(main())

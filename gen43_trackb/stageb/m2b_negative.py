"""Negative controls for the M2-B certificates: each mutates one genuine certificate.

Expected verdicts were fixed from the mathematics before the suite was run. A pass shows the checks
reject these specific wrong claims; it is not a proof that every wrong claim is rejected.
"""
import copy
import json


def _get(certs, cid):
    for c in certs:
        if c["claim_id"] == cid:
            return copy.deepcopy(c)
    raise KeyError(cid)


def _bump_first_coeff(poly):
    p = copy.deepcopy(poly)
    e, v = p["terms"][0]
    p["terms"][0] = [e, v + "1" if "/" not in v else v.replace("/", "1/", 1)]
    return p


def negatives(certs):
    out = []

    def add(name, c, expect, note):
        c["claim_id"] = "NEG-" + name
        c["depends_on"] = []
        out.append((c, expect, note))

    c = _get(certs, "G5-B00-clifford"); c["objects"]["claimed_det_M"] = "-81"
    add("det-M-sign", c, "REFUTED", "det M = 81, not -81")
    c = _get(certs, "G5-B01-LLdag-general"); c["objects"]["claimed_factor"] = "2"
    add("LLdag-factor-2", c, "REFUTED", "L L^dag = 3|xi|^2 I, not 2|xi|^2 I")
    c = _get(certs, "G5-B02-LLdag-ray"); c["objects"]["claimed_dependence"] = {"L": []}
    add("L-dependence-empty", c, "REFUTED", "L depends on tau along the ray")
    c = _get(certs, "G5-B03-reduction-LP-C1L"); c["objects"]["mode"] = "ray"; c["variables"]["names"] = ["mu", "eps", "pip", "tau"]
    c["objects"]["model"] = {"b1": "1", "b2": "1/3", "m2": "823/142944"}
    add("reduction-wrong-mode", c, "ERROR", "reduction is checked only in general mode")
    c = _get(certs, "G5-B03-reduction-LP-C1L"); c["objects"]["claimed_dependence"]["d0P"] = ["eps", "lt", "m", "xi1", "xi2", "xi3", "xi4"]
    add("d0P-without-pip", c, "REFUTED", "P depends on pip (only A does not)")
    c = _get(certs, "G5-B04-detS0-factorization"); c["objects"]["claimed_factors"][0] = _bump_first_coeff(c["objects"]["claimed_factors"][0])
    add("detS0-factor-perturbed", c, "REFUTED", "one coefficient of one factor changed")
    c = _get(certs, "G5-B04-detS0-factorization"); c["objects"]["claimed_factors"] = c["objects"]["claimed_factors"][:3]
    add("detS0-factor-dropped", c, "REFUTED", "a factor removed")
    c = _get(certs, "G5-B04-detS0-factorization"); c["objects"]["claimed_dependence"]["detS0"] = ["eps", "mu", "tau"]
    add("detS0-depends-on-tau", c, "REFUTED", "det S0 does not depend on tau")
    c = _get(certs, "G5-B05-detS0-nonzero-example-box"); c["domain"] = [["13/100", "133/1000"], ["-10", "10"]]
    add("detS0-box-contains-zero", c, "REFUTED_OR_INCONCLUSIVE", "det S0 vanishes near |eps| ~ 8.82 at the witness")
    c = _get(certs, "G5-B05-detS0-nonzero-example-box"); c["objects"]["factor_signs"][0] = "<0" if c["objects"]["factor_signs"][0] == ">0" else ">0"
    add("detS0-box-wrong-sign", c, "REFUTED_OR_INCONCLUSIVE", "a factor's sign claimed wrongly")
    c = _get(certs, "G5-B06-kernel-chart"); c["objects"]["claimed_delta_factors"] = c["objects"]["claimed_delta_factors"][:2]
    add("chart-delta-wrong", c, "REFUTED", "delta = (1 - tau^2)^2, not (1 - tau)^2")
    c = _get(certs, "G5-B06-kernel-chart"); c["objects"]["claimed_dependence"]["K"] = []
    add("chart-K-constant", c, "REFUTED", "K depends on tau")
    c = _get(certs, "G5-B07-restricted-PK-KA"); c["objects"]["zero_blocks"] = [[0, 4, 0, 12]]
    add("restricted-zero-block-too-big", c, "REFUTED", "rows 0..3 are nonzero in columns 2, 3")
    c = _get(certs, "G5-B07-restricted-PK-KA"); c["objects"]["claimed_parity"]["has_odd_mu_terms"] = False
    add("restricted-claims-even-in-mu", c, "REFUTED", "d0 A has odd powers of mu: depends on lam, not only lam^2")
    c = _get(certs, "G5-B07-restricted-PK-KA"); c["objects"]["claimed_dependence"]["d0A"] = ["eps", "mu", "pip", "tau"]
    add("restricted-A-depends-on-pip", c, "REFUTED", "A is independent of pip")
    c = _get(certs, "G5-B09-dispersion"); c["objects"]["claimed_Qhat"] = _bump_first_coeff(c["objects"]["claimed_Qhat"])
    add("dispersion-Qhat-perturbed", c, "REFUTED", "one coefficient of Qhat changed")
    c = _get(certs, "G5-B09-dispersion")
    q = c["objects"]["claimed_Qhat"]; q["terms"] = [[[e[0] + 1] + e[1:], v] if e[0] == 0 else [e, v] for e, v in q["terms"]]
    q["terms"].sort()
    add("dispersion-Qhat-odd-in-x", c, "REFUTED", "Qhat with odd powers of x")
    c = _get(certs, "G5-B10-frozen-consistency"); c["objects"]["slice_tau"] = "1/9"
    add("frozen-wrong-slice-point", c, "REFUTED", "tau = 1/9 is not the slice crossing")
    c = _get(certs, "G5-B10-frozen-consistency"); c["objects"]["frozen_lc_factors"][0] = _bump_first_coeff(c["objects"]["frozen_lc_factors"][0])
    add("frozen-lc-perturbed", c, "REFUTED", "frozen lc_x(Q) factor changed")
    c = _get(certs, "G5-B10-frozen-consistency"); c["objects"]["model"]["b2"] = "1/2"
    add("frozen-wrong-b2", c, "REFUTED_OR_ERROR", "b2 = 1/2 is not the witness; lc no longer matches")
    c = _get(certs, "G5-B10-frozen-consistency"); c["objects"]["model"]["m2"] = "823/142945"
    c["objects"]["witness_mu2"] = "2469/142945"
    add("frozen-wrong-m2", c, "REFUTED_OR_ERROR", "m^2 changed by one unit in the denominator")
    c = _get(certs, "G5-B08-R8-rank-bound"); c["coefficient_representation"] = {"type": "QQ"}
    add("g5-with-QQ-rep", c, "ERROR", "g5 claims must declare QQI")
    c = _get(certs, "G5-B08-R8-rank-bound"); c["variables"]["branch"] = "lam=-sqrt(lam2)"
    add("negative-branch", c, "ERROR", "only the positive branch is declared")
    c = _get(certs, "G5-B08-R8-rank-bound"); c["variables"]["names"] = ["mu", "eps", "tau", "pip"]
    add("variables-order", c, "ERROR", "ring order is fixed")
    c = _get(certs, "G5-B08-R8-rank-bound"); k = sorted(c["input_hashes"])[0]; c["input_hashes"][k] = "0" * 64
    add("input-hash-mismatch", c, "ERROR", "input hash differs from the M0 record")
    c = _get(certs, "G5-B08-R8-rank-bound"); c["input_hashes"] = {}
    add("input-hashes-empty", c, "INCONCLUSIVE", "a G-5 claim must be bound to M0-verified inputs")
    c = _get(certs, "G5-B11-frozen-matrix"); c["objects"]["pip"] = "1/3"
    add("POS-frozen-matrix-other-pip", c, "CERTIFIED",
        "positive control: (P - r)K is pi'-independent because K lies in ker L (frozen R5). The first draft of this "
        "suite expected REFUTED here; that expectation was wrong and was corrected after the run")
    c = _get(certs, "G5-B11-frozen-matrix"); c["objects"]["claimed_constant"] = ["-" + c["objects"]["claimed_constant"][0], "0"]
    add("frozen-matrix-wrong-constant", c, "REFUTED", "constant sign flipped")
    c = _get(certs, "G5-B11-frozen-matrix"); c["objects"]["eta_per_eps_mu"] = "11913"
    add("frozen-matrix-wrong-eta-map", c, "REFUTED", "eta = 11912 eps mu (35736/3)")
    c = _get(certs, "G5-B11-frozen-matrix"); c["input_hashes"].pop("rarita-schwinger-off-slice/data/m2_extended_certificate.json")
    add("frozen-matrix-unbound-file", c, "INCONCLUSIVE", "frozen bytes are only available when bound by input_hashes")
    # ---- B2 ----
    c = _get(certs, "G5-B12-general-charts"); c["objects"]["cover"] = [0]
    add("charts-single-cover", c, "REFUTED", "delta_1 alone vanishes on the xi1 axis: not positive definite")
    c = _get(certs, "G5-B12-general-charts"); c["objects"]["claimed_dependence"]["K_0"] = ["xi2", "xi3", "xi4"]
    add("charts-K1-dependence", c, "REFUTED", "K_1 depends on all four xi components")
    c = _get(certs, "G5-B13-ray-chart2"); c["objects"]["claimed_delta_factors"][0] = {"nvars": 4, "terms": [[[0, 0, 0, 0], "1"], [[0, 0, 0, 2], "-1"]]}
    add("chart2-delta-1-minus-tau2", c, "REFUTED", "delta_2 = (1 + tau^2)^2")
    c = _get(certs, "G5-B13-ray-chart2")
    c["objects"]["claimed_delta_factors"] = [{"nvars": 4, "terms": [[[0, 0, 0, 0], "-1"], [[0, 0, 0, 2], "-1"]]}] * 2
    add("chart2-delta-negative-factors", c, "REFUTED",
        "(-(1 + tau^2))^2 has the right product but its factors are not the positive form the nonvanishing argument uses")
    c = _get(certs, "G5-B14-rotation-equivariance"); c["objects"]["spinor_sign"] = "+"
    add("rotation-wrong-spinor-sign", c, "REFUTED", "the spinor factor is I - t G^i G^j")
    c = _get(certs, "G5-B14-rotation-equivariance"); c["objects"]["planes"] = [[0, 2]]
    add("rotation-plane-13", c, "REFUTED", "a (1,3) rotation mixes the planes of the background field")
    # ---- B3 ----
    c = _get(certs, "G5-B15-parity"); c["objects"]["witness_entry"] = [0, 2]
    add("parity-even-entry-as-witness", c, "REFUTED", "entry (0,2) of d0A is even in mu at that point (no odd-mu witness)")
    c = _get(certs, "G5-B07z-zero-blocks"); c["objects"]["zero_blocks"] = [[0, 4, 2, 12], [8, 12, 0, 8]]
    add("zero-blocks-too-big", c, "REFUTED", "rows 0..3 are nonzero in columns 2, 3")
    c = _get(certs, "G5-B16-slice-multiplicity"); c["objects"]["slice_tau"] = "1/9"
    add("slice-multiplicity-wrong-tau", c, "REFUTED", "tau = 1/9 is not the slice crossing")
    c = _get(certs, "G5-B17-endpoint-chart2"); c["objects"]["claimed_Qhat"] = _bump_first_coeff(c["objects"]["claimed_Qhat"])
    add("endpoint-wrong-Qhat", c, "REFUTED", "perturbed Qhat")
    c = _get(certs, "G5-B20-crossing-poly-and-disc"); c["objects"]["claimed_g"] = _bump_first_coeff(c["objects"]["claimed_g"])
    add("crossing-poly-perturbed", c, "REFUTED", "one coefficient of g changed")
    c = _get(certs, "G5-B20-crossing-poly-and-disc"); c["objects"]["claimed_disc_factors"] = c["objects"]["claimed_disc_factors"][1:]
    add("disc-factor-dropped", c, "REFUTED", "disc has a factor eps^2 (both eps factors needed)")
    c = _get(certs, "G5-B21-critical-mu0"); c["objects"]["nu_c"] = "49695209/39214303"
    add("critical-wrong-nu", c, "REFUTED", "not a root of d0 at mu = 0")
    c = _get(certs, "G5-B22-jordan-slice-crossing"); c["objects"]["claimed_ranks"] = [12, 8, 7, 6, 6]
    add("jordan-claims-J3", c, "REFUTED", "J3 + 3J1 would have ranks (12, 8, 7, 6, 6)")
    c = _get(certs, "G5-B22-jordan-slice-crossing"); c["objects"]["chain"]["v2"], c["objects"]["chain"]["v1"] = c["objects"]["chain"]["v1"], c["objects"]["chain"]["v2"]
    add("jordan-chain-swapped", c, "REFUTED", "v1 and v2 swapped")
    c = _get(certs, "G5-B22-jordan-slice-crossing")
    c["objects"]["chain"]["v2"] = [[str(2 * __import__("fractions").Fraction(a)), str(2 * __import__("fractions").Fraction(b))]
                                   for a, b in c["objects"]["chain"]["v2"]]
    add("jordan-chain-v2-doubled", c, "REFUTED", "(A - r)(2 v2) = 2 v1 != v1; isolates the chain relation")
    c = _get(certs, "G5-B23-ranks-slice-tau=1/5"); c["objects"]["claimed_ranks"] = [12, 8, 6, 6]
    add("ranks-offcrossing-claims-jordan", c, "REFUTED", "off the crossing A - r is semisimple on its eigenspace")
    c = _get(certs, "G5-B25-free-limit-ranks"); c["objects"]["claimed_ranks"] = [12, 8, 6, 6]
    add("free-limit-claims-jordan", c, "REFUTED", "free limit: rank 6 = rank^2 (diagonalizable)")
    c = _get(certs, "G5-B26-roots-eps=-1-tau=0"); c["objects"]["claimed_class"] = "real; y<0: 0; y=0: 0; 0<y<r^2: 2; y=r^2: 0; y>r^2: 0"
    add("roots-wrong-class", c, "REFUTED", "both y-roots are > r^2 there")
    c = _get(certs, "G5-B27-S0-entries"); c["objects"]["factor_of_entry"] = [1, 0, 2, 3]
    add("S0-entries-wrong-permutation", c, "REFUTED", "factors assigned to the wrong diagonal entries")
    c = _get(certs, "G5-B28-spectral-parity"); c["objects"]["claimed_even_eps"] = False
    add("spectral-parity-denied", c, "REFUTED", "Qhat is even in eps alone")
    c = _get(certs, "G5-B19-C1-square"); c["objects"]["mode"] = "ray"
    add("C1square-wrong-mode", c, "ERROR", "general mode only")
    # ---- B4 ----
    c = _get(certs, "G5-B29-threshold-eps_L"); q = c["objects"]["claimed_quadratic_in_v"]; q[0] = str(int(q[0]) + 1)
    add("threshold-perturbed-quadratic", c, "REFUTED", "the frozen quadratic with its constant term changed by 1")
    c = _get(certs, "G5-B29-threshold-eps_U"); c["objects"]["isolating_interval_v"] = ["40", "41"]
    add("threshold-wrong-interval", c, "REFUTED", "eps_U^2 ~ 39.58 is not in (40, 41)")
    c = _get(certs, "G5-B30-slice-window"); c["objects"]["claimed_roots"]["tau1"] = []
    add("window-root-omitted", c, "REFUTED", "g(mu, 0, 1) has one positive root in mu^2")
    c = _get(certs, "G5-B30-slice-window"); c["objects"]["claimed_roots"]["tau0"][0] = ["1/50", "1/25"]
    add("window-wrong-interval", c, "REFUTED",
        "no root of g(mu, 0, 0) in mu^2 in (0.02, 0.04). The first draft used (0.01, 0.02), which does contain the root "
        "(mu^2 ~ 0.01625); that expectation was wrong and was corrected after the run")
    c = _get(certs, "G5-B31-real-roots-witness-band"); c["domain"][1] = ["-10", "10"]
    add("real-roots-box-past-detS0-zero", c, "REFUTED_OR_INCONCLUSIVE", "det S0 vanishes at |eps| ~ 8.82 at the witness")
    c = _get(certs, "G5-B31-real-roots-witness-band"); c["objects"]["d0_sign"] = -1
    add("real-roots-wrong-d0-sign", c, "REFUTED", "d0 > 0 on the box")
    c = _get(certs, "G5-B32-nonreal-roots-mu=1/5-eps=0-tau=1/2"); c["objects"]["claimed_class"] = "real; y<0: 0; y=0: 0; 0<y<r^2: 2; y=r^2: 0; y>r^2: 0"
    add("nonreal-claimed-real", c, "REFUTED", "both y-roots are negative there")
    c = _get(certs, "G5-B33-full-P-pip=1-tau=1/10"); c["objects"]["claimed_ranks"] = [16, 12, 10, 10]
    add("full-P-pip1-claims-geo4", c, "REFUTED", "at pi' = 1 the constraint roots add two eigenvectors (geo 6)")
    c = _get(certs, "G5-B34-slice-double-root-tau=1/5"); c["objects"]["y0"] = "1"
    add("double-root-wrong-y0", c, "REFUTED", "y0 is not 1 there")
    c = _get(certs, "G5-B31-real-roots-witness-band"); c["domain"] = [["13/100", "7/50"], ["-1", "1"], ["0", "1"]]
    add("real-roots-gap-strip", c, "INCONCLUSIVE", "D has a tangential (double) zero at tau = 0 in this strip; Bernstein cannot prove D > 0")
    c = _get(certs, "G5-B34-slice-double-root-tau=1/5"); c["objects"]["y0"] = "1"; c["objects"]["claimed_ranks"] = [12, 12]
    add("double-root-y0-isolated", c, "REFUTED", "with y0 = 1 the rank claim [12, 12] is true, so only the y0 check can refute it")
    c = _get(certs, "G5-B34-slice-double-root-tau=1/5"); c["objects"]["claimed_ranks"] = [12, 8, 6, 6]
    add("double-root-claims-jordan", c, "REFUTED", "the slice double root is semisimple")
    # ---- B5 (expectations fixed before the run, from the pre-registration GEN43_B5_PREREGISTRATION_2026-11-26_2215) ----
    def _pref(prefix):
        for c in certs:
            if c["claim_id"].startswith(prefix):
                return copy.deepcopy(c)
        raise KeyError(prefix)
    c = _pref("G5-B36-offslice-crossing-tau=11/100"); c["objects"]["claimed_ranks"] = [12, 8, 6, 6]
    add("offslice-claims-slice-jordan", c, "REFUTED", "off the slice the crossing is J2 + 3 J1 (alg 5, geo 4 at the light root), not J2 + J2")
    c = _pref("G5-B36-offslice-crossing-tau=11/100"); c["objects"]["theta"]["interval"] = ["0", "10"]
    add("offslice-nonisolating-theta", c, "ERROR", "(0, 10) contains two positive roots of the quartic in theta")
    c = _pref("G5-B36-offslice-crossing-tau=11/100"); c["objects"]["point"]["tau"] = "1/7"
    add("offslice-not-a-crossing", c, "REFUTED", "the same theta at tau = 1/7 is not a zero of Qhat(r)")
    c = _pref("G5-B36-offslice-crossing-tau=1/10"); c["objects"]["claimed_ranks"] = [12, 8, 8, 8]
    add("offslice-claims-semisimple", c, "REFUTED", "the light root carries a J2 block at the crossing")
    c = _pref("G5-B37-tau0-double-root-mu=13/100"); c["objects"]["y0"] = "1"
    add("tau0-wrong-y0", c, "REFUTED", "Qhat is not d0 (y - 1)^2 at that point")
    c = _pref("G5-B37-tau0-double-root-mu=13/100"); c["objects"]["claimed_ranks"] = [12, 8, 7, 7]
    add("tau0-claims-jordan", c, "REFUTED", "the tau = 0 off-light double root is semisimple")
    c = _pref("G5-B38-real-roots-mu=13/100"); c["objects"]["claimed_c"] = str(2 * __import__("fractions").Fraction(c["objects"]["claimed_c"]))
    add("sqbox-wrong-c", c, "REFUTED", "D(tau = 0) = c S^2 only for the generator's c")
    c = _pref("G5-B38-real-roots-mu=13/100"); c["objects"]["claimed_c"] = "-1"
    add("sqbox-nonpositive-c", c, "ERROR", "c must be > 0 for the sum-of-squares argument")
    c = _pref("G5-B38-real-roots-mu=13/100"); c["objects"]["claimed_S"] = _bump_first_coeff(c["objects"]["claimed_S"])
    add("sqbox-wrong-S", c, "REFUTED", "a perturbed S does not square to D(tau = 0)/c")
    c = _pref("G5-B38-real-roots-mu=13/100"); c["domain"][1] = ["-10", "10"]
    add("sqbox-past-detS0-zero", c, "REFUTED_OR_INCONCLUSIVE", "det S0 vanishes inside |eps| < 10 on this strip")
    c = _pref("G5-B38-real-roots-mu=13/100"); c["objects"]["d0_sign"] = -1
    add("sqbox-wrong-d0-sign", c, "REFUTED", "d0 > 0 on C0")
    c = _pref("G5-B38-tiling-mu=13/100"); c["objects"]["leaves"] = c["objects"]["leaves"][1:]
    add("tiling-missing-leaf", c, "REFUTED", "the strip is no longer covered")
    c = _pref("G5-B39-boundary-outside-mu=13/100"); c["objects"]["claimed_class"] = _get(certs, c["claim_id"].replace("outside", "inside"))["objects"]["claimed_class"]
    add("boundary-outside-claimed-inside-class", c, "REFUTED", "just outside the first det S0 = 0 curve one y-root is negative")
    # Isolating controls added after the first B5 mutant run (3 checks were not isolated; disclosed in the B5 report)
    c = _pref("G5-B36-offslice-crossing-tau=11/100"); c["objects"]["point"]["tau"] = "1/7"; c["objects"]["claimed_ranks"] = [12, 8, 8]
    add("offslice-not-a-crossing-isolated", c, "REFUTED",
        "the rank claim [12, 8, 8] is true at this non-crossing point, so only the crossing check can refute it")
    c = _pref("G5-B37-tau0-double-root-mu=13/100"); c["objects"]["y0"] = "1/2"; c["objects"]["claimed_ranks"] = [12, 12]
    add("tau0-wrong-y0-isolated", c, "REFUTED", "1/2 is not an eigenvalue of A^2 there, so [12, 12] is true; only the y0 check can refute")
    c = _pref("G5-B38-real-roots-mu=13/100"); c["objects"]["max_depth"] = 0
    add("sqbox-depth0-positive-control", c, "CERTIFIED",
        "pre-run expectation was INCONCLUSIVE (Bernstein needing subdivision); it was wrong: the leaf is proven at depth 0. "
        "Kept as a positive control; the unproven path is covered by a broken-object unit test instead")
    # ---- B6 (expectations fixed before the run, GEN43_B6_PREREGISTRATION_2026-11-26_2350 and its addendum) ----
    c = _pref("G5-B40-real-roots-a0sq-mu=13/100"); c["objects"]["claimed_q"] = _bump_first_coeff(c["objects"]["claimed_q"])
    add("a0sq-wrong-q", c, "REFUTED", "a perturbed q does not square to a0/c0")
    c = _pref("G5-B40-real-roots-a0sq-mu=13/100"); c["objects"]["claimed_c0"] = "-" + c["objects"]["claimed_c0"]
    add("a0sq-negative-c0", c, "ERROR", "c0 must be > 0")
    c = _pref("G5-B40-real-roots-a0sq-mu=13/100"); c["objects"]["claimed_c0"] = str(2 * __import__("fractions").Fraction(c["objects"]["claimed_c0"]))
    add("a0sq-wrong-c0", c, "REFUTED", "a0 = c0 q^2 only for the generator's c0")
    c = _pref("G5-B40-real-roots-a0sq-mu=13/100"); c["objects"]["d0_sign"] = -1
    add("a0sq-d0-sign-minus", c, "ERROR", "the a0 >= 0 argument needs d0 > 0")
    c = _pref("G5-B40-real-roots-a0sq-mu=13/100"); c["objects"]["D_method"] = "magic"
    add("a0sq-unknown-D-method", c, "ERROR", "D_method must be plain or sq")
    c = _pref("G5-B40-real-roots-a0sq-mu=13/100"); c["domain"][1] = ["0", "10"]
    add("a0sq-past-detS0-zero", c, "REFUTED_OR_INCONCLUSIVE", "det S0 vanishes near eps ~ 9.15 at mu = 0.13")
    c = _pref("G5-B40-tiling-mu=13/100"); c["objects"]["leaves"] = c["objects"]["leaves"][:-1]
    add("b40-tiling-missing-leaf", c, "REFUTED", "the strip is no longer covered")
    c = _pref("G5-B41-zero-speed-mu=3/25"); c["objects"]["claimed_ranks"] = [12, 11, 10, 10]
    add("zero-speed-claims-jordan", c, "REFUTED", "x = 0 is semisimple there (ranks 12, 10, 10)")
    c = _pref("G5-B41-zero-speed-mu=3/25"); c["objects"]["point"]["tau"] = "1/5"
    add("zero-speed-not-on-q0", c, "REFUTED", "the same theta at tau = 1/5 is off q = 0, so a0 != 0")
    c = _pref("G5-B41-zero-speed-mu=3/25"); c["objects"]["point"]["tau"] = "1/5"; c["objects"]["claimed_ranks"] = [12, 12]
    add("zero-speed-not-on-q0-isolated", c, "REFUTED", "off q = 0, A is invertible so [12, 12] is true; only the a0 check can refute")
    # ---- B6.2 (coverage audit 2026-11-27: claim-data refutation branches that no control had ever reached;
    #      expectations fixed before the run) ----
    c = _pref("G5-B07-restricted-PK-KA"); c["objects"]["claimed_parity"]["invariant_mu_eps_flip"] = False
    add("b07-wrong-flip-invariance-claim", c, "REFUTED", "d0*A IS invariant under (mu, eps) -> (-mu, -eps)")
    c = _pref("G5-B09-dispersion"); c["objects"]["claimed_dependence"]["Qhat"] = ["eps", "mu", "x"]
    add("b09-wrong-Qhat-dependence-claim", c, "REFUTED", "Qhat depends on tau too")
    c = _pref("G5-B13-ray-chart2"); c["objects"]["claimed_delta_factors"] = c["objects"]["claimed_delta_factors"][:1]
    add("b13-delta2-one-factor-only", c, "REFUTED", "delta_2 = (1 + tau^2)^2, not 1 + tau^2")
    c = _pref("G5-B21-critical-mu0"); c["objects"]["claimed_constant_mu0"] = str(2 * __import__("fractions").Fraction(c["objects"]["claimed_constant_mu0"]))
    add("b21-wrong-mu0-constant", c, "REFUTED", "d0 at mu = 0 is the product with the generator's constant only")
    c = _pref("G5-B22-jordan-slice-crossing"); c["objects"]["chain"]["v1"] = [["0", "0"] for _ in c["objects"]["chain"]["v1"]]
    add("b22-zero-chain-vector", c, "REFUTED", "a Jordan chain needs v1 != 0")
    c = _pref("G5-B22-jordan-slice-crossing"); ch = c["objects"]["chain"]; ch["v2"] = ch["v1"]; ch["v1"] = [["0", "0"] for _ in ch["v1"]]
    add("b22-zero-chain-vector-isolated", c, "REFUTED",
        "v2 := the eigenvector, v1 := 0: (A - r) v2 = 0 = v1 holds, so only the v1 != 0 check can refute")
    c = _pref("G5-B28-spectral-parity"); c["objects"]["claimed_even_mu"] = False
    add("b28-wrong-even-mu-claim", c, "REFUTED", "Qhat IS even in mu alone")
    c = _pref("G5-B40-real-roots-a0sq-mu=13/100"); c["objects"]["claimed_c"] = str(2 * __import__("fractions").Fraction(c["objects"]["claimed_c"]))
    add("b40-sq-wrong-c", c, "REFUTED", "D(tau = 0) = c S^2 only for the generator's c")
    return out


def matches(verdict, expect):
    return verdict in expect.split("_OR_") if "_OR_" in expect else verdict == expect

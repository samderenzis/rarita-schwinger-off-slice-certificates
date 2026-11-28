"""Stage A synthetic fixtures (v0.2.7 §9 exit criteria (1)-(9)).

Each fixture is (certificate, expected verdict, expected reason substring or None, criteria).
Expected verdicts were set from the mathematics before the suite was run.
Nothing here uses G-5 matrices, real parameters or frozen code.
"""
from . import m1_slice_oracle as M1

S = "gen43-cert/1"


def cert(cid, ctype, rep, objects, domain=None, enclosures=None, inequalities=None, depends_on=None):
    c = {"schema_version": S, "claim_id": cid, "claim_type": ctype, "system": "synthetic",
         "variables": {}, "coefficient_representation": rep, "objects": objects,
         "depends_on": depends_on or [], "input_hashes": {}, "generator": "stageA-fixtures 0.1.0",
         "verdict_generator": "CERTIFIED"}
    if domain is not None:
        c["domain"] = domain
    if enclosures is not None:
        c["enclosures"] = enclosures
    if inequalities is not None:
        c["inequalities"] = inequalities
    return c


QQ = {"type": "QQ"}


def mp(n, terms):
    """terms: list of (exponent list, "p/q")"""
    return {"nvars": n, "terms": sorted([[list(e), c] for e, c in terms])}


def AE(p, a, b):
    return {"type": "AEVAL", "p": p, "interval": [a, b]}


def CF(q, a, b, irr):
    return {"type": "CFIELD", "q": q, "interval": [a, b], "irreducibility": irr}


def build():
    F = []
    def add(c, v, why, crit, sub=None):
        F.append({"certificate": c, "expected_verdict": v, "expected_reason": why, "criteria": crit, "expected_subclaims": sub})
    C, I = "CERTIFIED", "INCONCLUSIVE"
    ALLK = {"K-Y": C, "K-EX": C, "K-UN": C, "K-RG": C}
    ALLC = {"C-EX": C, "C-UN": C, "C-TR": C}

    # ---------- (1) irreducibility certificates: valid accepted, invalid rejected ----------
    add(cert("C1-lowdeg-x3m2", "minpoly", CF(["-2", "0", "0", "1"], "1", "2", {"kind": "lowdeg"}), {}), "CERTIFIED", None, [1])
    add(cert("C1-lowdeg-x3m3xp1", "minpoly", CF(["1", "-3", "0", "1"], "0", "1", {"kind": "lowdeg"}), {}), "CERTIFIED", None, [1])
    add(cert("C1-lowdeg-reducible-x2m4", "minpoly", CF(["-4", "0", "1"], "1", "3", {"kind": "lowdeg"}), {}), "REFUTED", "irreducibility", [1, 5])
    add(cert("C1-modular-x5mxm1-p5", "minpoly", CF(["-1", "-1", "0", "0", "0", "1"], "1", "2", {"kind": "modular", "primes": [5]}), {}), "CERTIFIED", None, [1])
    add(cert("C1-modular-x5mxm1-p2-only", "minpoly", CF(["-1", "-1", "0", "0", "0", "1"], "1", "2", {"kind": "modular", "primes": [2]}), {}), "INCONCLUSIVE", "irreducibility", [1, 5])
    add(cert("C1-modular-notprime", "minpoly", CF(["-1", "-1", "0", "0", "0", "1"], "1", "2", {"kind": "modular", "primes": [4]}), {}), "INCONCLUSIVE", "irreducibility", [1])
    add(cert("C1-biquadratic-2-3", "minpoly", CF(["1", "0", "-10", "0", "1"], "3", "4", {"kind": "biquadratic", "a": "2", "b": "3"}), {}), "CERTIFIED", None, [1, 3])
    add(cert("C1-biquadratic-ab-square", "minpoly", CF(["36", "0", "-20", "0", "1"], "4", "5", {"kind": "biquadratic", "a": "2", "b": "8"}), {}), "INCONCLUSIVE", "irreducibility", [1, 5])

    # ---------- (2) exact ZERO vs nonzero on algebraic fixtures ----------
    s2 = AE(["-2", "0", "1"], "1", "2")  # theta = sqrt 2
    add(cert("C2-sqrt2-theta2m2-zero", "algebraic_sign", s2, {"element": ["-2", "0", "1"], "claimed": "ZERO"}), "CERTIFIED", None, [2])
    add(cert("C2-sqrt2-thetam1-pos", "algebraic_sign", s2, {"element": ["-1", "1"], "claimed": "POSITIVE"}), "CERTIFIED", None, [2])
    add(cert("C2-sqrt2-thetam1-wrongclaim", "algebraic_sign", s2, {"element": ["-1", "1"], "claimed": "NEGATIVE"}), "REFUTED", None, [2])
    add(cert("C2-sqrt2-near-decimal-neg", "algebraic_sign", s2, {"element": ["-14142135623730951/10000000000000000", "1"], "claimed": "NEGATIVE"}), "CERTIFIED", None, [2])
    add(cert("C2-sqrt2-near-decimal-pos", "algebraic_sign", s2, {"element": ["-14142135623730950/10000000000000000", "1"], "claimed": "POSITIVE"}), "CERTIFIED", None, [2])
    c3 = AE(["-2", "0", "0", "1"], "1", "2")  # theta = 2^(1/3)
    add(cert("C2-cbrt2-theta3m2-zero", "algebraic_sign", c3, {"element": ["-2", "0", "0", "1"], "claimed": "ZERO"}), "CERTIFIED", None, [2])
    add(cert("C2-cbrt2-theta2m3/2-pos", "algebraic_sign", c3, {"element": ["-3/2", "0", "1"], "claimed": "POSITIVE"}), "CERTIFIED", None, [2])
    add(cert("C2-qsqrt-3m2sqrt2-pos", "algebraic_sign", {"type": "QSQRT", "d": 2}, {"element": {"a": "3", "b": "-2"}, "claimed": "POSITIVE"}), "CERTIFIED", None, [2])
    add(cert("C2-qsqrt-1m-sqrt2-neg", "algebraic_sign", {"type": "QSQRT", "d": 2}, {"element": {"a": "1", "b": "-1"}, "claimed": "NEGATIVE"}), "CERTIFIED", None, [2])
    add(cert("C2-qsqrt-zero", "algebraic_sign", {"type": "QSQRT", "d": 6}, {"element": {"a": "0", "b": "0"}, "claimed": "ZERO"}), "CERTIFIED", None, [2])
    # cross-check AEVAL against QSQRT: 3 - 2 sqrt2 via AEVAL
    add(cert("C2-aeval-3m2theta-pos", "algebraic_sign", s2, {"element": ["3", "-2"], "claimed": "POSITIVE"}), "CERTIFIED", None, [2])

    # ---------- (3) primitive-element representation ----------
    th = AE(["1", "0", "-10", "0", "1"], "3", "4")  # theta = sqrt2 + sqrt3 ~ 3.146
    gens_ok = [{"name": "sqrt2", "h": ["0", "-9/2", "0", "1/2"], "p": ["-2", "0", "1"], "interval": ["1", "2"]},
               {"name": "sqrt3", "h": ["0", "11/2", "0", "-1/2"], "p": ["-3", "0", "1"], "interval": ["1", "2"]}]
    add(cert("C3-primitive-sqrt2-sqrt3", "algebraic_generators", th, {"generators": gens_ok}), "CERTIFIED", None, [3])
    gens_wrongroot = [{"name": "minus-sqrt2?", "h": ["0", "-9/2", "0", "1/2"], "p": ["-2", "0", "1"], "interval": ["-2", "-1"]}]
    add(cert("C3-primitive-wrong-root", "algebraic_generators", th, {"generators": gens_wrongroot}), "REFUTED", None, [3])
    gens_wrongexpr = [{"name": "sqrt2-bad", "h": ["0", "-4", "0", "1/2"], "p": ["-2", "0", "1"], "interval": ["1", "2"]}]
    add(cert("C3-primitive-wrong-expression", "algebraic_generators", th, {"generators": gens_wrongexpr}), "REFUTED", None, [3])

    # ---------- (4) splitting on reducible submitted polynomials ----------
    red = AE(["2", "-3", "1"], "3/2", "5/2")  # (x-1)(x-2), theta = 2
    add(cert("C4-reducible-theta-2-zero", "algebraic_sign", red, {"element": ["-2", "1"], "claimed": "ZERO"}), "CERTIFIED", None, [4])
    add(cert("C4-reducible-theta-1-pos", "algebraic_sign", red, {"element": ["-1", "1"], "claimed": "POSITIVE"}), "CERTIFIED", None, [4])
    red2 = AE(["6", "0", "-5", "0", "1"], "3/2", "2")  # (x^2-2)(x^2-3), theta = sqrt3
    add(cert("C4-reducible-quartic-x2m3-zero", "algebraic_sign", red2, {"element": ["-3", "0", "1"], "claimed": "ZERO"}), "CERTIFIED", None, [4])
    add(cert("C4-reducible-quartic-x2m2-pos", "algebraic_sign", red2, {"element": ["-2", "0", "1"], "claimed": "POSITIVE"}), "CERTIFIED", None, [4])
    add(cert("C4-reducible-rank2", "rank_exact", red, {"matrix": [[["-2", "1"], ["1"]], [["1"], ["-1", "1"]]], "claimed_rank": 2}), "CERTIFIED", None, [4])
    add(cert("C4-reducible-rank1", "rank_exact", red, {"matrix": [[["-2", "1"], ["-2", "1"]], [["1"], ["1"]]], "claimed_rank": 1}), "CERTIFIED", None, [4])
    add(cert("C4-reducible-rank-wrongclaim", "rank_exact", red, {"matrix": [[["-2", "1"], ["-2", "1"]], [["1"], ["1"]]], "claimed_rank": 2}), "REFUTED", None, [4])
    add(cert("C4-reducible-sqrt3-rank", "rank_exact", red2, {"matrix": [[["-3", "0", "1"], ["0", "1"]], [["0", "1"], ["1"]]], "claimed_rank": 2}), "CERTIFIED", None, [4])

    # ---------- (5) INCONCLUSIVE when irreducibility / field construction cannot be certified ----------
    add(cert("C5-x4p1-modular-fails", "minpoly", CF(["1", "0", "0", "0", "1"], "0", "1", {"kind": "modular", "primes": [3, 5, 7]}), {}), "INCONCLUSIVE", "irreducibility", [5])
    add(cert("C5-biquadratic-via-modular-fails", "minpoly", CF(["1", "0", "-10", "0", "1"], "3", "4", {"kind": "modular", "primes": [5, 7, 11, 13]}), {}), "INCONCLUSIVE", "irreducibility", [5])
    add(cert("C5-minpoly-with-AEVAL-not-a-field", "minpoly", th, {}), "INCONCLUSIVE", "CFIELD", [5])
    add(cert("C5-CFIELD-no-certificate", "minpoly", CF(["-2", "0", "1"], "1", "2", {}), {}), "INCONCLUSIVE", "irreducibility", [5])
    add(cert("C5-CFIELD-reducible-x2m3xp2", "minpoly", CF(["2", "-3", "1"], "3/2", "5/2", {"kind": "lowdeg"}), {}), "REFUTED", "irreducibility", [5])

    # ---------- (6) containment: S1 / S2 rejected at the containment step ----------
    x2 = mp(1, [([2], "1")])
    add(cert("C6-S1-radius-understated", "enclosure_box", QQ, {"poly": x2}, domain=[["0", "1"]],
             enclosures=[{"lo": "0", "hi": "9/10"}], inequalities=[{"bound": "hi", "op": "<", "value": "1"}]), "REFUTED", "CONTAINMENT FAILED", [6])
    add(cert("C6-correct-enclosure", "enclosure_box", QQ, {"poly": x2}, domain=[["0", "1"]],
             enclosures=[{"lo": "0", "hi": "1"}], inequalities=[{"bound": "hi", "op": "<=", "value": "1"}]), "CERTIFIED", None, [6])
    lin = mp(1, [([0], "1/3"), ([1], "1")])
    add(cert("C6-S2-inward-rounding", "enclosure_box", QQ, {"poly": lin}, domain=[["0", "1"]],
             enclosures=[{"lo": "3334/10000", "hi": "13334/10000"}], inequalities=[{"bound": "lo", "op": ">", "value": "1/3"}]), "REFUTED", "CONTAINMENT FAILED", [6])
    cub = mp(1, [([3], "1"), ([1], "-1")])
    add(cert("C6-S2-cubic-interior-extremum", "enclosure_box", QQ, {"poly": cub, "max_depth": 10}, domain=[["-1", "1"]],
             enclosures=[{"lo": "-38/100", "hi": "38/100"}]), "REFUTED", "CONTAINMENT FAILED", [6])
    add(cert("C6-cubic-correct-subdivided", "enclosure_box", QQ, {"poly": cub, "max_depth": 10}, domain=[["-1", "1"]],
             enclosures=[{"lo": "-39/100", "hi": "39/100"}]), "CERTIFIED", None, [6])
    add(cert("C6-S1-algebraic-point", "algebraic_enclosure", s2, {"element": ["0", "1"]},
             enclosures=[{"lo": "141/100", "hi": "1414/1000"}]), "REFUTED", "CONTAINMENT FAILED", [6])
    add(cert("C6-algebraic-point-correct", "algebraic_enclosure", s2, {"element": ["0", "1"]},
             enclosures=[{"lo": "1414/1000", "hi": "1415/1000"}]), "CERTIFIED", None, [6])
    one = mp(1, [([0], "1")])
    xp1 = mp(1, [([0], "1"), ([1], "1")])
    mxm1 = mp(1, [([0], "-1"), ([1], "-1")])
    add(cert("C6-rational-positive-den", "enclosure_box", QQ, {"num": one, "den": xp1, "den_sign": 1, "delta": "1"},
             domain=[["0", "1"]], enclosures=[{"lo": "1/2", "hi": "1"}]), "CERTIFIED", None, [6])
    add(cert("C6-rational-negative-den-normalized", "enclosure_box", QQ, {"num": one, "den": mxm1, "den_sign": -1, "delta": "1"},
             domain=[["0", "1"]], enclosures=[{"lo": "-1", "hi": "-1/2"}]), "CERTIFIED", None, [6])
    add(cert("C6-rational-den-sign-misdeclared", "enclosure_box", QQ, {"num": one, "den": mxm1, "den_sign": 1, "delta": "1"},
             domain=[["0", "1"]], enclosures=[{"lo": "-1", "hi": "-1/2"}]), "REFUTED", "CONTAINMENT FAILED", [6])

    # ---------- (7) Krawczyk K-Y / K-EX / K-UN / K-RG on toy systems ----------
    f1 = mp(1, [([2], "1"), ([0], "-2")])
    add(cert("C7-sqrt2-all-certified", "krawczyk", QQ, {"F": [f1], "unknowns": 1, "X": [["14/10", "15/10"]], "x_tilde": ["145/100"], "Y": [["7/20"]]}),
        "CERTIFIED", None, [7], ALLK)
    add(cert("C7-singular-Y-trap", "krawczyk", QQ, {"F": [f1], "unknowns": 1, "X": [["14/10", "15/10"]], "x_tilde": ["145/100"], "Y": [["0"]]}),
        "INCONCLUSIVE", None, [7], {"K-Y": I, "K-EX": I, "K-UN": I, "K-RG": I})
    add(cert("C7-no-root-box", "krawczyk", QQ, {"F": [f1], "unknowns": 1, "X": [["2", "3"]], "x_tilde": ["5/2"], "Y": [["1/5"]]}),
        "INCONCLUSIVE", None, [7], {"K-Y": C, "K-EX": I, "K-UN": C, "K-RG": C})
    add(cert("C7-wide-box-contraction-fails", "krawczyk", QQ, {"F": [f1], "unknowns": 1, "X": [["0", "3"]], "x_tilde": ["3/2"], "Y": [["1/2"]]}),
        "INCONCLUSIVE", None, [7], {"K-Y": C, "K-EX": I, "K-UN": I, "K-RG": I})
    f2a = mp(2, [([2, 0], "1"), ([0, 2], "1"), ([0, 0], "-1")])
    f2b = mp(2, [([1, 0], "1"), ([0, 1], "-1")])
    add(cert("C7-circle-line-2d", "krawczyk", QQ, {"F": [f2a, f2b], "unknowns": 2, "X": [["6/10", "8/10"], ["6/10", "8/10"]],
                                                 "x_tilde": ["7/10", "7/10"], "Y": [["7/20", "1/2"], ["7/20", "-1/2"]]}), "CERTIFIED", None, [7], ALLK)
    fc = mp(2, [([1, 0], "1"), ([0, 1], "-1")])  # x - c
    sqrt2c = {"representation": {"type": "QSQRT", "d": 2}, "element": {"a": "0", "b": "1"}}
    add(cert("C7-algebraic-constant-enclosure", "krawczyk", QQ, {"F": [fc], "unknowns": 1, "constants": [sqrt2c],
                                                                "X": [["1", "2"]], "x_tilde": ["3/2"], "Y": [["1"]]}), "CERTIFIED", None, [7], ALLK)
    add(cert("C7-claimed-K-understated", "krawczyk", QQ, {"F": [f1], "unknowns": 1, "X": [["14/10", "15/10"]], "x_tilde": ["145/100"],
                                                         "Y": [["7/20"]], "claimed_K": [["1414/1000", "1415/1000"]]}), "REFUTED", "CONTAINMENT FAILED", [6, 7])
    phi1 = mp(1, [([2], "1"), ([0], "-2")])
    add(cert("C7-crossing1d-unique", "crossing_1d", QQ, {"phi": phi1, "interval": ["1", "2"]}), "CERTIFIED", None, [7], ALLC)
    phi2 = mp(1, [([2], "1"), ([1], "-3"), ([0], "56/25")])  # (s-3/2)^2 - 1/100: two roots in [1,2]
    add(cert("C7-crossing1d-two-roots", "crossing_1d", QQ, {"phi": phi2, "interval": ["1", "2"]}), "INCONCLUSIVE", None, [7], {"C-EX": I, "C-UN": I, "C-TR": I})
    phic = mp(2, [([1, 0], "1"), ([0, 1], "-1")])
    add(cert("C7-crossing1d-algebraic-constant", "crossing_1d", QQ, {"phi": phic, "interval": ["1", "2"], "constants": [sqrt2c]}), "CERTIFIED", None, [7], ALLC)

    # ---------- (9) QSQRT canonical radicand ----------
    add(cert("C9-normalize-4/9-is-QQ", "qsqrt_normalize", QQ, {"radicand": "4/9", "claimed": {"type": "QQ", "value": "2/3"}}), "CERTIFIED", None, [9])
    add(cert("C9-normalize-4/9-claimed-QSQRT-d1", "qsqrt_normalize", QQ, {"radicand": "4/9", "claimed": {"type": "QSQRT", "d": 1, "factor": "2/3"}}), "REFUTED", None, [9])
    add(cert("C9-normalize-1-is-QQ", "qsqrt_normalize", QQ, {"radicand": "1", "claimed": {"type": "QQ", "value": "1"}}), "CERTIFIED", None, [9])
    add(cert("C9-normalize-8/3", "qsqrt_normalize", QQ, {"radicand": "8/3", "claimed": {"type": "QSQRT", "d": 6, "factor": "2/3"}}), "CERTIFIED", None, [9])
    add(cert("C9-normalize-12-noncanonical-claim", "qsqrt_normalize", QQ, {"radicand": "12", "claimed": {"type": "QSQRT", "d": 12, "factor": "1"}}), "REFUTED", None, [9])
    add(cert("C9-normalize-negative", "qsqrt_normalize", QQ, {"radicand": "-2", "claimed": {"type": "QSQRT", "d": 2, "factor": "1"}}), "REFUTED", None, [9])
    add(cert("C9-rep-d1-rejected", "algebraic_sign", {"type": "QSQRT", "d": 1}, {"element": {"a": "1", "b": "1"}, "claimed": "POSITIVE"}), "ERROR", "QSQRT", [9])
    add(cert("C9-rep-d4-rejected", "algebraic_sign", {"type": "QSQRT", "d": 4}, {"element": {"a": "1", "b": "1"}, "claimed": "POSITIVE"}), "ERROR", "QSQRT", [9])

    # ---------- M1 slice oracle outputs, checked independently by M-V ----------
    add(M1.certificate("1/2", "1", "M1-lam2=1/2-m=1"), "CERTIFIED", None, ["M1"])
    add(M1.certificate("3/8", "2", "M1-lam2=3/8-m=2-rational"), "CERTIFIED", None, ["M1"])
    bad = M1.certificate("1/2", "1", "M1-S3-wrong-branch")
    bad["objects"]["q"] = {"type": "QSQRT", "d": 3, "factor": "-1/3"}
    add(bad, "REFUTED", None, ["M1", "S3"])

    # ---------- supporting checks: identity, sign, tiling, minors, inverse norm, depends_on ----------
    x, y = [1, 0], [0, 1]
    add(cert("X-identity-ok", "poly_identity", QQ, {"lhs": mp(2, [([2, 0], "1"), ([0, 2], "-1")]),
                                                    "rhs_product": [mp(2, [([1, 0], "1"), ([0, 1], "-1")]), mp(2, [([1, 0], "1"), ([0, 1], "1")])]}), "CERTIFIED", None, ["X"])
    add(cert("X-identity-wrong", "poly_identity", QQ, {"lhs": mp(1, [([2], "1")]), "rhs": mp(1, [([2], "1"), ([0], "1/1000000")])}), "REFUTED", None, ["X"])
    rect = [["0", "1"], ["0", "1"]]
    add(cert("X-tiling-ok", "tiling", QQ, {"leaves": [[["0", "1/2"], ["0", "1"]], [["1/2", "1"], ["0", "1/2"]], [["1/2", "1"], ["1/2", "1"]]]}, domain=rect), "CERTIFIED", None, ["X", "S4"])
    add(cert("X-tiling-gap", "tiling", QQ, {"leaves": [[["0", "1/2"], ["0", "1"]], [["1/2", "1"], ["0", "1/2"]]]}, domain=rect), "REFUTED", None, ["X", "S4"])
    add(cert("X-tiling-overlap", "tiling", QQ, {"leaves": [[["0", "6/10"], ["0", "1"]], [["1/2", "1"], ["0", "1"]]]}, domain=rect), "REFUTED", None, ["X", "S4"])
    add(cert("X-tiling-overlap-and-gap-equal-volume", "tiling", QQ,
             {"leaves": [[["0", "6/10"], ["0", "1"]], [["1/2", "1"], ["0", "8/10"]]]}, domain=rect), "REFUTED", "overlap", ["X", "S4"])
    M = [[mp(2, [([1, 0], "1"), ([0, 0], "2")]), mp(2, [([0, 1], "1")])], [mp(2, [([0, 0], "1")]), mp(2, [([0, 0], "1")])]]
    add(cert("X-minor-positive-on-box", "minor_nonzero_on_box", QQ, {"matrix": M, "rows": [0, 1], "cols": [0, 1], "sign": ">0"}, domain=rect), "CERTIFIED", None, ["X"])
    M2 = [[mp(2, [([1, 0], "1")]), mp(2, [([0, 1], "1")])], [mp(2, [([0, 0], "1")]), mp(2, [([0, 0], "1")])]]
    add(cert("X-S6-minor-vanishes-in-box", "minor_nonzero_on_box", QQ, {"matrix": M2, "rows": [0, 1], "cols": [0, 1], "sign": ">0"}, domain=rect), "REFUTED", None, ["X", "S6"])
    add(cert("X-S6-minor-only-at-sample-point", "minor_nonzero_on_box", QQ,
             {"matrix": [[mp(2, [([1, 0], "1"), ([0, 0], "-1/2")])]], "rows": [0], "cols": [0], "sign": ">0"},
             domain=[["0", "1"], ["0", "1"]]), "REFUTED", None, ["X", "S6"])
    B = [[mp(1, [([0], "2"), ([1], "1/10")]), mp(1, [([0], "0")])], [mp(1, [([0], "0")]), mp(1, [([0], "3")])]]
    add(cert("X-inverse-norm", "inverse_norm_on_box", QQ, {"B": B, "R": [["1/2", "0"], ["0", "1/3"]]}, domain=[["0", "1"]]), "CERTIFIED", None, ["X"])
    add(cert("X-sign-on-box", "poly_sign_on_box", QQ, {"poly": mp(2, [([2, 0], "1"), ([0, 2], "1"), ([0, 0], "1/10")]), "sign": ">0", "max_depth": 4}, domain=[["-1", "1"], ["-1", "1"]]), "CERTIFIED", None, ["X"])
    add(cert("X-dep-base-small-domain", "poly_sign_on_box", QQ, {"poly": mp(1, [([0], "1"), ([1], "1")]), "sign": ">0"}, domain=[["0", "1/2"]]), "CERTIFIED", None, ["X"])
    add(cert("X-dep-domain-not-contained", "poly_sign_on_box", QQ, {"poly": mp(1, [([0], "1"), ([1], "1")]), "sign": ">0"}, domain=[["0", "1"]],
             depends_on=["X-dep-base-small-domain"]), "INCONCLUSIVE", "domain", ["X"])
    add(cert("X-dep-on-refuted", "poly_sign_on_box", QQ, {"poly": mp(1, [([0], "1"), ([1], "1")]), "sign": ">0"}, domain=[["0", "1"]],
             depends_on=["X-identity-wrong"]), "INCONCLUSIVE", "dependency", ["X"])
    add(cert("X-float-rejected", "poly_identity", QQ, {"lhs": mp(1, [([0], "1")]), "rhs": mp(1, [([0], "1")]), "note": 0.5}), "ERROR", "float", ["X"])
    return F


# =====================================================================
# Revision R1 (2026-11-26): regression fixtures for the review findings and hardening.
# Expected verdicts set from the specification before running.
# =====================================================================
def build_r1():
    F = []
    C, I, E, R = "CERTIFIED", "INCONCLUSIVE", "ERROR", "REFUTED"

    def add(c, v, why, crit, sub=None):
        F.append({"certificate": c, "expected_verdict": v, "expected_reason": why, "criteria": crit, "expected_subclaims": sub})

    f1 = mp(1, [([2], "1"), ([0], "-2")])
    nob = {"F": [f1], "unknowns": 1, "X": [["2", "3"]], "x_tilde": ["5/2"], "Y": [["1/5"]]}
    s2b = {"F": [f1], "unknowns": 1, "X": [["14/10", "15/10"]], "x_tilde": ["145/100"], "Y": [["7/20"]]}
    sgy = {"F": [f1], "unknowns": 1, "X": [["14/10", "15/10"]], "x_tilde": ["145/100"], "Y": [["0"]]}
    # ---- Finding 1: Krawczyk claims contract ----
    for tag, cl, why in (("empty", [], "non-empty list"), ("blank", [""], "unknown Krawczyk sub-claim"),
                         ("unknown", ["UNKNOWN"], "unknown Krawczyk sub-claim"), ("mixed", ["K-EX", "UNKNOWN"], "unknown Krawczyk sub-claim"),
                         ("duplicate", ["K-EX", "K-EX"], "duplicate Krawczyk sub-claim"), ("lowercase", ["k-ex"], "unknown Krawczyk sub-claim")):
        add(cert(f"R1-F1-claims-{tag}", "krawczyk", QQ, {**nob, "claims": cl}), E, why, ["R-F1"])
    add(cert("R1-F1-claims-not-a-list", "krawczyk", QQ, {**nob, "claims": "K-EX"}), E, "claims", ["R-F1"])
    add(cert("R1-F1-claims-null", "krawczyk", QQ, {**nob, "claims": None}), E, "claims", ["R-F1"])
    add(cert("R1-F1-only-KUN-no-root-box", "krawczyk", QQ, {**nob, "claims": ["K-UN"]}), C, None, ["R-F1"], {"K-UN": C})
    add(cert("R1-F1-only-KEX-no-root-box", "krawczyk", QQ, {**nob, "claims": ["K-EX"]}), I, None, ["R-F1"], {"K-EX": I})
    add(cert("R1-F1-only-KEX-sqrt2", "krawczyk", QQ, {**s2b, "claims": ["K-EX"]}), C, None, ["R-F1"], {"K-EX": C})
    add(cert("R1-F1-only-KEX-singular-Y", "krawczyk", QQ, {**sgy, "claims": ["K-EX"]}), I, None, ["R-F1"], {"K-EX": I})
    add(cert("R1-F1-default-all-four", "krawczyk", QQ, dict(nob)), I, None, ["R-F1"], {"K-Y": C, "K-EX": I, "K-UN": C, "K-RG": C})
    # ---- 2B Krawczyk edge cases ----
    xm1 = mp(1, [([1], "1"), ([0], "-1")])
    add(cert("R1-K-zero-width-at-root", "krawczyk", QQ, {"F": [xm1], "unknowns": 1, "X": [["1", "1"]], "x_tilde": ["1"], "Y": [["1"]]}),
        C, None, ["R-H"], {"K-Y": C, "K-EX": C, "K-UN": C, "K-RG": C})
    add(cert("R1-K-zero-width-not-root", "krawczyk", QQ, {"F": [f1], "unknowns": 1, "X": [["3/2", "3/2"]], "x_tilde": ["3/2"], "Y": [["1/3"]]}),
        I, None, ["R-H"], {"K-Y": C, "K-EX": I, "K-UN": C, "K-RG": C})
    xx = mp(1, [([1], "1")])
    add(cert("R1-K-root-on-boundary-closed-inclusion", "krawczyk", QQ, {"F": [xx], "unknowns": 1, "X": [["0", "1"]], "x_tilde": ["1/2"], "Y": [["1"]]}),
        C, None, ["R-H"], {"K-Y": C, "K-EX": C, "K-UN": C, "K-RG": C})
    add(cert("R1-K-bad-inverse-approximation", "krawczyk", QQ, {**s2b, "Y": [["1"]]}), I, None, ["R-H"], {"K-Y": C, "K-EX": I, "K-UN": I, "K-RG": I})
    add(cert("R1-K-Y-wrong-dimension", "krawczyk", QQ, {**s2b, "Y": [["1", "0"], ["0", "1"]]}), E, None, ["R-H"])
    add(cert("R1-K-Y-ragged", "krawczyk", QQ, {**s2b, "Y": [["1", "0"], ["0"]]}), E, "ragged", ["R-H"])
    add(cert("R1-K-unknowns-bool", "krawczyk", QQ, {**s2b, "unknowns": True}), E, "integer", ["R-H"])
    add(cert("R1-K-xtilde-outside-X", "krawczyk", QQ, {**s2b, "x_tilde": ["2"]}), E, None, ["R-H"])
    add(cert("R1-K-constant-bits-negative", "krawczyk", QQ,
             {"F": [mp(2, [([1, 0], "1"), ([0, 1], "-1")])], "unknowns": 1, "X": [["1", "2"]], "x_tilde": ["3/2"], "Y": [["1"]],
              "constants": [{"representation": {"type": "QSQRT", "d": 2}, "element": {"a": "0", "b": "1"}, "bits": -5}]}), E, "bits", ["R-H"])
    # ---- 2A box checks ----
    x1 = mp(1, [([1], "1")])
    add(cert("R1-B-degenerate-box-zero-value", "poly_sign_on_box", QQ, {"poly": x1, "sign": ">0"}, domain=[["0", "0"]]), R, None, ["R-H"])
    add(cert("R1-B-boundary-equality-nonstrict", "poly_sign_on_box", QQ, {"poly": x1, "sign": ">=0"}, domain=[["0", "1"]]), C, None, ["R-H"])
    add(cert("R1-B-boundary-equality-strict", "poly_sign_on_box", QQ, {"poly": x1, "sign": ">0"}, domain=[["0", "1"]]), R, None, ["R-H"])
    add(cert("R1-B-declared-subdivision-gap", "poly_sign_on_box", QQ, {"poly": mp(1, [([1], "1"), ([0], "1")]), "sign": ">0",
             "subdivision": [[["0", "1/2"]]]}, domain=[["0", "1"]]), I, None, ["R-H"])
    add(cert("R1-B-declared-subdivision-duplicate-leaf", "poly_sign_on_box", QQ, {"poly": mp(1, [([1], "1"), ([0], "1")]), "sign": ">0",
             "subdivision": [[["0", "1/2"]], [["0", "1/2"]], [["1/2", "1"]]]}, domain=[["0", "1"]]), I, None, ["R-H"])
    add(cert("R1-B-negative-width-box", "poly_sign_on_box", QQ, {"poly": x1, "sign": ">=0"}, domain=[["1", "0"]]), E, "box", ["R-H"])
    add(cert("R1-B-unknown-sign-string", "poly_sign_on_box", QQ, {"poly": x1, "sign": "=>0"}, domain=[["0", "1"]]), E, None, ["R-H"])
    add(cert("R1-B-max-depth-over-cap", "poly_sign_on_box", QQ, {"poly": x1, "sign": ">=0", "max_depth": 1000}, domain=[["0", "1"]]), E, "max_depth", ["R-H"])
    add(cert("R1-B-tiling-duplicate-boxes", "tiling", QQ, {"leaves": [[["0", "1/2"], ["0", "1"]], [["0", "1/2"], ["0", "1"]]]},
             domain=[["0", "1"], ["0", "1"]]), R, "overlap", ["R-H"])
    inv = mp(1, [([1], "1")])
    add(cert("R1-B-rational-den-vanishes-in-box", "enclosure_box", QQ, {"num": mp(1, [([0], "1")]), "den": inv, "den_sign": 1, "delta": "1/10"},
             domain=[["-1", "1"]], enclosures=[{"lo": "-10", "hi": "10"}]), R, "CONTAINMENT FAILED", ["R-H"])
    add(cert("R1-B-rational-delta-zero", "enclosure_box", QQ, {"num": mp(1, [([0], "1")]), "den": mp(1, [([0], "1"), ([1], "1")]), "den_sign": 1, "delta": "0"},
             domain=[["0", "1"]], enclosures=[{"lo": "1/2", "hi": "1"}]), I, "NOT PROVEN", ["R-H"])
    add(cert("R1-B-inequality-unknown-bound", "enclosure_box", QQ, {"poly": mp(1, [([2], "1")])}, domain=[["0", "1"]],
             enclosures=[{"lo": "0", "hi": "1"}], inequalities=[{"bound": "LOW", "op": "<=", "value": "1"}]), E, "inequality", ["R-H"])
    add(cert("R1-B-inequality-unknown-op", "enclosure_box", QQ, {"poly": mp(1, [([2], "1")])}, domain=[["0", "1"]],
             enclosures=[{"lo": "0", "hi": "1"}], inequalities=[{"bound": "hi", "op": "=<", "value": "1"}]), E, "inequality", ["R-H"])
    add(cert("R1-B-exponent-bool", "poly_identity", QQ, {"lhs": {"nvars": 2, "terms": [[[True, False], "1"]]},
             "rhs": {"nvars": 2, "terms": [[[1, 0], "1"]]}}), E, "exponents", ["R-H"])
    # ---- matrices ----
    add(cert("R1-M-ragged-rank", "rank_exact", QQ, {"matrix": [["1", "0"], ["0", "0", "5"]], "claimed_rank": 1}), E, "ragged", ["R-H"])
    add(cert("R1-M-claimed-rank-bool", "rank_exact", QQ, {"matrix": [["1", "0"], ["0", "1"]], "claimed_rank": True}), E, "integer", ["R-H"])
    Mok = [[mp(2, [([1, 0], "1"), ([0, 0], "2")]), mp(2, [([0, 1], "1")])], [mp(2, [([0, 0], "1")]), mp(2, [([0, 0], "1")])]]
    rect = [["0", "1"], ["0", "1"]]
    add(cert("R1-M-minor-negative-index", "minor_nonzero_on_box", QQ, {"matrix": Mok, "rows": [-2, -1], "cols": [0, 1], "sign": ">0"}, domain=rect), E, "index", ["R-H"])
    add(cert("R1-M-minor-bool-index", "minor_nonzero_on_box", QQ, {"matrix": Mok, "rows": [True, False], "cols": [0, 1], "sign": ">0"}, domain=rect), E, "index", ["R-H"])
    add(cert("R1-M-minor-out-of-range", "minor_nonzero_on_box", QQ, {"matrix": Mok, "rows": [0, 2], "cols": [0, 1], "sign": ">0"}, domain=rect), E, "index", ["R-H"])
    add(cert("R1-M-minor-repeated-index", "minor_nonzero_on_box", QQ, {"matrix": Mok, "rows": [0, 0], "cols": [0, 1], "sign": ">0"}, domain=rect), E, "distinct", ["R-H"])
    # ---- 2C AEVAL ----
    add(cert("R1-A-interval-two-roots", "algebraic_sign", AE(["-2", "0", "1"], "-2", "2"), {"element": ["0", "1"], "claimed": "POSITIVE"}), E, "isolate", ["R-H"])
    add(cert("R1-A-endpoint-is-root", "algebraic_sign", AE(["-4", "0", "1"], "1", "2"), {"element": ["0", "1"], "claimed": "POSITIVE"}), E, "endpoint", ["R-H"])
    add(cert("R1-A-interval-no-root", "algebraic_sign", AE(["-2", "0", "1"], "2", "3"), {"element": ["0", "1"], "claimed": "POSITIVE"}), E, "isolate", ["R-H"])
    add(cert("R1-A-constant-polynomial", "algebraic_sign", AE(["5"], "0", "1"), {"element": ["1"], "claimed": "POSITIVE"}), E, "degree", ["R-H"])
    add(cert("R1-A-repeated-root-squarefree-part", "algebraic_sign", AE(["4", "0", "-4", "0", "1"], "1", "2"),
             {"element": ["-2", "0", "1"], "claimed": "ZERO"}), C, None, ["R-H"])
    cub3 = AE(["-6", "11", "-6", "1"], "5/2", "7/2")  # (x-1)(x-2)(x-3), theta = 3
    add(cert("R1-A-adversarial-factor-cofactor-kept", "algebraic_sign", cub3, {"element": ["2", "-3", "1"], "claimed": "POSITIVE"}), C, None, ["R-H"])
    add(cert("R1-A-adversarial-factor-theta-3-zero", "algebraic_sign", cub3, {"element": ["-3", "1"], "claimed": "ZERO"}), C, None, ["R-H"])
    add(cert("R1-A-adversarial-factor-wrong-zero-claim", "algebraic_sign", cub3, {"element": ["-2", "1"], "claimed": "ZERO"}), R, None, ["R-H"])
    # ---- 2D irreducibility ----
    add(cert("R1-I-repeated-factor-lowdeg-deg4", "minpoly", CF(["4", "0", "-4", "0", "1"], "1", "2", {"kind": "lowdeg"}), {}), I, "irreducibility", ["R-H"])
    add(cert("R1-I-repeated-factor-modular", "minpoly", CF(["4", "0", "-4", "0", "1"], "1", "2", {"kind": "modular", "primes": [5]}), {}), I, "irreducibility", ["R-H"])
    add(cert("R1-I-cubic-rational-root-1/2", "minpoly", CF(["-1", "2", "-1", "2"], "0", "1", {"kind": "lowdeg"}), {}), R, "irreducibility", ["R-H"])
    add(cert("R1-I-prime-as-string", "minpoly", CF(["-1", "-1", "0", "0", "0", "1"], "1", "2", {"kind": "modular", "primes": ["5"]}), {}), I, "irreducibility", ["R-H"])
    add(cert("R1-I-primes-not-list", "minpoly", CF(["-1", "-1", "0", "0", "0", "1"], "1", "2", {"kind": "modular", "primes": 5}), {}), I, "irreducibility", ["R-H"])
    add(cert("R1-I-biquadratic-a-equals-b", "minpoly", CF(["0", "0", "-8", "0", "1"], "2", "3", {"kind": "biquadratic", "a": "2", "b": "2"}), {}), I, "irreducibility", ["R-H"])
    add(cert("R1-I-biquadratic-missing-b", "minpoly", CF(["1", "0", "-10", "0", "1"], "3", "4", {"kind": "biquadratic", "a": "2"}), {}), E, None, ["R-H"])
    add(cert("R1-I-biquadratic-wrong-polynomial", "minpoly", CF(["1", "0", "-9", "0", "1"], "2", "4", {"kind": "biquadratic", "a": "2", "b": "3"}), {}), I, "irreducibility", ["R-H"])
    add(cert("R1-I-kind-missing", "minpoly", CF(["-2", "0", "0", "1"], "1", "2", {"primes": [5]}), {}), I, "irreducibility", ["R-H"])
    # ---- 2E QSQRT ----
    add(cert("R1-Q-radicand-zero", "qsqrt_normalize", QQ, {"radicand": "0", "claimed": {"type": "QQ", "value": "0"}}), R, "rejected", ["R-H"])
    add(cert("R1-Q-rep-d8-noncanonical", "algebraic_sign", {"type": "QSQRT", "d": 8}, {"element": {"a": "0", "b": "1"}, "claimed": "POSITIVE"}), E, "QSQRT", ["R-H"])
    add(cert("R1-Q-rep-d-string", "algebraic_sign", {"type": "QSQRT", "d": "2"}, {"element": {"a": "0", "b": "1"}, "claimed": "POSITIVE"}), E, "QSQRT", ["R-H"])
    add(cert("R1-Q-rep-d-negative", "algebraic_sign", {"type": "QSQRT", "d": -2}, {"element": {"a": "0", "b": "1"}, "claimed": "POSITIVE"}), E, "QSQRT", ["R-H"])
    add(cert("R1-Q-sign-close-call", "algebraic_sign", {"type": "QSQRT", "d": 2}, {"element": {"a": "-99", "b": "70"}, "claimed": "NEGATIVE"}), C, None, ["R-H"])
    add(cert("R1-Q-sign-close-call-wrong", "algebraic_sign", {"type": "QSQRT", "d": 2}, {"element": {"a": "-99", "b": "70"}, "claimed": "POSITIVE"}), R, None, ["R-H"])
    add(cert("R1-Q-normalize-equivalent-50/9", "qsqrt_normalize", QQ, {"radicand": "50/9", "claimed": {"type": "QSQRT", "d": 2, "factor": "5/3"}}), C, None, ["R-H"])
    return F


def _ident(cid, l, r, deps=None, domain=None):
    c = cert(cid, "poly_identity", QQ, {"lhs": mp(1, [([0], l)]), "rhs": mp(1, [([0], r)])}, depends_on=deps)
    if domain is not None:
        c["domain"] = domain
    return c


def _box_sign(cid, domain, deps=None):
    return cert(cid, "poly_sign_on_box", QQ, {"poly": mp(1, [([0], "1"), ([1], "1")]), "sign": ">0"}, domain=domain, depends_on=deps)


def batch_cases():
    """Finding 2 and dependency-rule regression batches: (name, certs, expected verdicts, expected batch status)."""
    E, C, R, I = "ERROR", "CERTIFIED", "REFUTED", "INCONCLUSIVE"
    nid = _ident("tmp", "1", "1")
    del nid["claim_id"]
    sp = _ident("has space", "1", "1")
    em = _ident("", "1", "1")
    mal = _ident("MAL", "1", "1")
    mal["depends_on"] = "BASE"
    bad = _ident("BADDEP-TARGET", "1", "1")
    bad["schema_version"] = "wrong"
    return [
        ("B-A-identical-ids-both-valid", [_ident("DUP", "1", "1"), _ident("DUP", "2", "2")], [E, E], "FAIL"),
        ("B-B-invalid-then-valid-duplicate", [_ident("DUP", "0", "1"), _ident("DUP", "1", "1")], [E, E], "FAIL"),
        ("B-C-valid-then-invalid-duplicate", [_ident("DUP", "1", "1"), _ident("DUP", "0", "1")], [E, E], "FAIL"),
        ("B-D-missing-claim-id", [nid, _ident("OK", "1", "1")], [E, C], "FAIL"),
        ("B-D2-empty-and-space-ids", [em, sp], [E, E], "FAIL"),
        ("B-E-dependency-on-duplicated-id", [_ident("DUP", "1", "1"), _ident("DUP", "1", "1"), _ident("Z", "1", "1", ["DUP"])], [E, E, E], "FAIL"),
        ("B-F-hash-association", [_ident("H1", "0", "1"), _ident("H2", "1", "1")], [R, C], "PASS"),
        ("B-G-case-insensitive-duplicate", [_ident("Ab", "1", "1"), _ident("ab", "1", "1")], [E, E], "FAIL"),
        ("B-H-transitive-dependency", [_ident("C-false", "0", "1"), _ident("B-mid", "1", "1", ["C-false"]), _ident("A-top", "1", "1", ["B-mid"])], [R, I, I], "PASS"),
        ("B-I-self-dependency", [_ident("SELF", "1", "1", ["SELF"])], [E], "FAIL"),
        ("B-J-two-cycle", [_ident("X1", "1", "1", ["X2"]), _ident("X2", "1", "1", ["X1"])], [E, E], "FAIL"),
        ("B-K-dependent-of-cycle", [_ident("Y1", "1", "1", ["Y2"]), _ident("Y2", "1", "1", ["Y1"]), _ident("W", "1", "1", ["Y1"])], [E, E, I], "FAIL"),
        ("B-L-malformed-depends-on", [_ident("BASE", "1", "1"), mal], [C, E], "FAIL"),
        ("B-M-missing-dependency", [_ident("LONE", "1", "1", ["NOT-THERE"])], [I], "PASS"),
        ("B-N-domain-broader-than-dependency", [_box_sign("SMALL", [["0", "1/2"]]), _box_sign("BIG", [["0", "1"]], ["SMALL"])], [C, I], "PASS"),
        ("B-N2-domain-contained", [_box_sign("BIG2", [["0", "1"]]), _box_sign("SMALL2", [["0", "1/2"]], ["BIG2"])], [C, C], "PASS"),
        ("B-O-dependency-on-malformed-certificate", [bad, _ident("USES-BAD", "1", "1", ["BADDEP-TARGET"])], [E, I], "PASS"),
        ("B-P-certified-chain", [_ident("P1", "1", "1"), _ident("P2", "1", "1", ["P1"]), _ident("P3", "1", "1", ["P2", "P1"])], [C, C, C], "PASS"),
    ]


# =====================================================================
# Revision R2: F3 vacuity / incomplete-evidence fixtures and batch cases.
# =====================================================================
def build_r2():
    F = []
    E, C = "ERROR", "CERTIFIED"

    def add(c, v, why, crit, sub=None):
        F.append({"certificate": c, "expected_verdict": v, "expected_reason": why, "criteria": crit, "expected_subclaims": sub})

    th = AE(["1", "0", "-10", "0", "1"], "3", "4")
    ok = [{"name": "sqrt2", "h": ["0", "-9/2", "0", "1/2"], "p": ["-2", "0", "1"], "interval": ["1", "2"]}]
    add(cert("R2-F3-generators-empty", "algebraic_generators", th, {"generators": []}), E, "non-empty", ["R2-F3"])
    add(cert("R2-F3-generators-missing", "algebraic_generators", th, {}), E, "non-empty", ["R2-F3"])
    add(cert("R2-F3-generators-null", "algebraic_generators", th, {"generators": None}), E, "non-empty", ["R2-F3"])
    add(cert("R2-F3-generators-not-list", "algebraic_generators", th, {"generators": {"h": ["0"]}}), E, "non-empty", ["R2-F3"])
    add(cert("R2-F3-generator-missing-p", "algebraic_generators", th, {"generators": [{"h": ["0", "1"], "interval": ["1", "2"]}]}), E, "needs h, p", ["R2-F3"])
    add(cert("R2-F3-generator-not-dict", "algebraic_generators", th, {"generators": ["sqrt2"]}), E, "needs h, p", ["R2-F3"])
    add(cert("R2-F3-generator-interval-3-entries", "algebraic_generators", th, {"generators": [{**ok[0], "interval": ["1", "2", "99"]}]}), E, "exactly two", ["R2-F3"])
    add(cert("R2-F3-generator-interval-1-entry", "algebraic_generators", th, {"generators": [{**ok[0], "interval": ["1"]}]}), E, "exactly two", ["R2-F3"])
    add(cert("R2-F3-one-valid-generator", "algebraic_generators", th, {"generators": ok}), C, None, ["R2-F3"])
    add(cert("R2-F3-aeval-interval-3-entries", "algebraic_sign", AE(["-2", "0", "1"], "1", "2") | {"interval": ["1", "2", "junk"]},
             {"element": ["0", "1"], "claimed": "POSITIVE"}), E, "exactly two", ["R2-F3"])
    add(cert("R2-F3-cfield-interval-1-entry", "minpoly", CF(["-2", "0", "0", "1"], "1", "2", {"kind": "lowdeg"}) | {"interval": ["1"]}, {}), E, "exactly two", ["R2-F3"])
    add(cert("R2-F3-crossing-interval-3-entries", "crossing_1d", QQ, {"phi": mp(1, [([2], "1"), ([0], "-2")]), "interval": ["1", "2", "3"]}), E, "exactly two", ["R2-F3"])
    add(cert("R2-F3-subdivision-empty", "poly_sign_on_box", QQ, {"poly": mp(1, [([1], "1"), ([0], "1")]), "sign": ">0", "subdivision": []},
             domain=[["0", "1"]]), E, "non-empty", ["R2-F3"])
    add(cert("R2-F3-enclosure-subdivision-empty", "enclosure_box", QQ, {"poly": mp(1, [([2], "1")]), "subdivision": []}, domain=[["0", "1"]],
             enclosures=[{"lo": "0", "hi": "1"}]), E, "non-empty", ["R2-F3"])
    add(cert("R2-F3-tiling-leaves-empty", "tiling", QQ, {"leaves": []}, domain=[["0", "1"]]), E, "non-empty", ["R2-F3"])
    add(cert("R2-F3-rhs-product-empty", "poly_identity", QQ, {"lhs": mp(1, [([0], "1")]), "rhs_product": []}), E, "non-empty", ["R2-F3"])
    add(cert("R2-F3-minor-rows-empty", "minor_nonzero_on_box", QQ, {"matrix": [[mp(1, [([0], "1")])]], "rows": [], "cols": [], "sign": ">0"},
             domain=[["0", "1"]]), E, "non-empty", ["R2-F3"])
    add(cert("R2-F3-enclosures-empty", "enclosure_box", QQ, {"poly": mp(1, [([2], "1")])}, domain=[["0", "1"]], enclosures=[]), E, "exactly one", ["R2-F3"])
    add(cert("R2-F3-krawczyk-F-empty", "krawczyk", QQ, {"F": [], "unknowns": 1, "X": [["0", "1"]], "x_tilde": ["1/2"], "Y": [["1"]]}), E, None, ["R2-F3"])
    add(cert("R2-F3-input-hashes-malformed", "poly_identity", QQ, {"lhs": mp(1, [([0], "1")]), "rhs": mp(1, [([0], "1")])}) | {"input_hashes": {"a.txt": "not-a-digest"}},
        E, "input_hashes", ["R2-F3"])
    add(cert("R2-input-hashes-present-not-verified", "poly_identity", QQ, {"lhs": mp(1, [([0], "1")]), "rhs": mp(1, [([0], "1")])}) | {"input_hashes": {"a.txt": "0" * 64}},
        C, None, ["R2-F3"])
    return F


def batch_cases_r2():
    E = "ERROR"
    return [
        ("B-R2-empty-batch", [], [], "FAIL"),
    ]

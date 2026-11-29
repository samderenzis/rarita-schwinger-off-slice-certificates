"""B0 negative controls (package v5 section 7; Amendment 1).  Each control is a certificate derived from a positive
certificate by one exact alteration, and records control_id, expected_verdict and expected_tag in its objects.

Pre-registered controls (pre-registration v2 5.5 and 4): O1-O9.  Supplementary (reported, not acceptance
criteria; OQ-2): SS-1, SS-4, SS-5, SS-8, SS-9, SA, SB, SC, SD, SE, SF, SG, SH.
SS-2, SS-7 (registered versions impossible: every p is irreducible) are the synthetic unit tests T-IRRED, T-MODF.
SS-6 is omitted (OQ-3).  O5 is built only if a sub-interval with an undecided d0 enclosure exists (U-4); otherwise
it is reported as not constructible, and nothing is substituted.
Pre-registration v2 Addendum 2 (proposed 2026-11-28 21:45): O5 is replaced in the pre-registered set by O5R
(d0 nonzero proof on a sub-interval of I that does not contain theta*; INCONCLUSIVE [NONZERO-d0]).  The O5
attempt is still made and reported; the undecidable-enclosure property stays covered by T_O5_SYNTHETIC, T-REFINE.
"""
import copy
from fractions import Fraction

from gen43_trackb import canon
from gen43_trackb.mv import poly as UP

from . import checker as CK
from . import generate_b0 as GEN
from . import qitheta as QT

PRE_REGISTERED = ("O1", "O2", "O3", "O4", "O5R", "O6", "O7", "O8", "O9")      # Addendum 2: O5R replaces O5
TAU0 = "11/100"


def _ctl(pos, control_id, verdict, tag, mutate, suffix=None):
    c = copy.deepcopy(pos)
    mutate(c)
    tau = c["objects"]["point"]["tau"]
    kind = c["claim_id"].split("-")[1]                     # B42 / B43 / B45
    c["claim_id"] = f"G5-{kind}-NEG-{control_id}{suffix or ''}-tau={tau}"
    c["objects"]["control_id"] = control_id
    c["objects"]["expected_verdict"] = verdict
    c["objects"]["expected_tag"] = tag
    c["verdict_generator"] = verdict
    return c


def _vec(c, key):
    p = QT.qpoly_from_json(c["objects"]["theta"]["p"])
    return QT.vec_from_json(c["objects"][key], 16, UP.deg(p)), p


def controls(positives, cert_dir):
    """Returns (list of control certificates, notes dict)."""
    by_id = {c["claim_id"]: c for c in positives}
    pos = by_id[f"G5-B42-explicit-chain-tau={TAU0}"]
    s43 = by_id[f"G5-B43-structure-tau={TAU0}"]
    s45 = by_id[f"G5-B45-structure-piprime-1_3-tau={TAU0}"]
    deps, b36 = GEN.load_dependencies(cert_dir)
    D = GEN.point_data(TAU0, b36, deps)
    K, p, Lm = D["K"], D["p"], D["Lm"]
    tau = Fraction(TAU0)
    out, notes = [], {}

    # O1: w + n, n = first vector of the generator's own exact ker L basis with (P - r) n != 0
    Lc = [[K.red(e) for e in row] for row in Lm]
    basis = GEN.nullspace(Lc, K)
    pick = None
    for idx, n in enumerate(basis):
        if not all(K.is_zero(x) for x in QT.mat_vec(D["B"], n, p)):
            pick = (idx, n)
            break
    if pick is None:
        notes["O1"] = "NOT CONSTRUCTIBLE: no ker L basis vector with (P - r) n != 0 found"
    else:
        idx, n = pick
        w, _ = _vec(pos, "w")
        w1 = [K.red(QT.zadd(a, b)) for a, b in zip(w, n)]

        def m_o1(c, w1=w1, n=n, idx=idx):
            c["objects"]["w"] = QT.vec_to_json(w1)
            c["objects"]["o1_perturbation"] = {"n": QT.vec_to_json(n), "basis_index": idx,
                                               "source": "generator ker L basis"}
            c["objects"]["o1_parent"] = {"claim_id": pos["claim_id"],
                                         "certificate_sha256": canon.sha256_bytes(canon.to_bytes(pos))}
        out.append(_ctl(pos, "O1", "REFUTED", "[CHAIN-c]", m_o1))

    # O2: v := 0, w := v_old (only the v != 0 test fails)
    def m_o2(c):
        v = c["objects"]["v"]
        c["objects"]["w"] = copy.deepcopy(v)
        c["objects"]["v"] = [[] for _ in range(16)]
    out.append(_ctl(pos, "O2", "REFUTED", "[NONZERO-v]", m_o2))

    # O3: w + e_1  (L e_1 = (1 - tau^2) Gamma^0 Gamma^3 Gamma^1 e_1 != 0)
    def m_o3(c):
        w, _ = _vec(c, "w")
        w[0] = QT.zadd(w[0], QT.zconst((Fraction(1), Fraction(0))))
        c["objects"]["w"] = QT.vec_to_json(w)
    out.append(_ctl(pos, "O3", "REFUTED", "[CHAIN-b]", m_o3))

    # O4: r := 1 + tau^2 + 1/100
    out.append(_ctl(pos, "O4", "REFUTED", "[R]",
                    lambda c: c["objects"].__setitem__("r", QT.q_to_str(1 + tau * tau + Fraction(1, 100)))))

    # O5: d0 nonzero proof on a sub-interval J of I whose enclosure contains 0, with max_refine 0
    o5 = _o5(positives, cert_dir)
    if o5 is None:
        notes["O5"] = ("NOT CONSTRUCTIBLE at any registered point: on every sub-interval of the registered "
                       "isolating interval that contains theta*, the enclosure of Re d0 already excludes 0 "
                       "(U-4). Nothing substituted. Replaced in the pre-registered set by O5R (Addendum 2).")
    else:
        out.append(o5)

    # O5R (Addendum 2): d0 nonzero proof on a sub-interval J of I that does NOT contain theta*
    out.append(_o5r(pos))

    # O6: interval [0, 2] (contains 2 roots of p at tau = 11/100)
    out.append(_ctl(pos, "O6", "INCONCLUSIVE", "[ISOLATION]",
                    lambda c: c["objects"]["theta"].__setitem__("interval", ["0", "2"])))

    # O7: k3 := xi3
    def m_o7(c):
        c["objects"]["covector"]["k"][2] = c["objects"]["covector"]["xi"][2]
    out.append(_ctl(pos, "O7", "REFUTED", "[CONVENTION]", m_o7))

    # O8: components 1 and 3 swapped consistently in k and xi
    def m_o8(c):
        a, b = 2 * tau, 1 - tau * tau
        c["objects"]["covector"]["xi"] = [QT.q_to_str(x) for x in (b, 0, a, 0)]
        c["objects"]["covector"]["k"] = [QT.q_to_str(x) for x in (b, 0, 3 * a, 0)]
    out.append(_ctl(pos, "O8", "REFUTED", "[CONVENTION]", m_o8))

    # O9: k4 := 3/10, xi4 := -1/10 (sign of xi4 flipped relative to E^T k)
    def m_o9(c):
        c["objects"]["covector"]["k"][3] = "3/10"
        c["objects"]["covector"]["xi"][3] = "-1/10"
    out.append(_ctl(pos, "O9", "REFUTED", "[CONVENTION]", m_o9))

    # ---------------- supplementary
    lo, hi = (Fraction(x) for x in pos["objects"]["theta"]["interval"])
    mid = (lo + hi) / 2
    out.append(_ctl(pos, "SS-1", "REFUTED", "[FACTOR-DIV]", lambda c: c["objects"]["theta"].__setitem__(
        "f_theta", QT.qpoly_to_json((-mid, Fraction(1))))))

    def m_ss4(c):
        c["objects"]["covector"]["k_ref"] = ["99/20", "0", "3", "0"]
        c["objects"]["covector"]["xi_ref"] = ["99/20", "0", "1", "0"]
        c["objects"]["covector"]["tau_ref"] = "9/11"
    out.append(_ctl(pos, "SS-4", "REFUTED", "[CONVENTION]", m_ss4))

    out.append(_ctl(s43, "SS-5", "REFUTED", "[STRUCTURE]",
                    lambda c: c["objects"].__setitem__("claimed_dims", [5, 5, 5])))
    out.append(_ctl(pos, "SS-8", "INCONCLUSIVE", "[SCOPE]",
                    lambda c: c["objects"].__setitem__("scope", "NEIGHBORHOOD")))

    def m_ss9(c):
        xi3 = Fraction(c["objects"]["covector"]["xi"][2])
        c["objects"]["covector"]["k"][2] = QT.q_to_str(xi3 * Fraction(c["objects"]["model"]["b2"]))
    out.append(_ctl(pos, "SS-9", "REFUTED", "[CONVENTION]", m_ss9))

    other = b36["9/100"]["objects"]["theta"]

    def m_sa(c):
        c["objects"]["theta"]["p"] = other["p"]
        c["objects"]["theta"]["f_theta"] = other["p"]
        c["objects"]["theta"]["interval"] = other["interval"]
        pp = QT.qpoly_from_json(other["p"])
        for key in ("v", "w"):     # keep entries reduced modulo the substituted p (schema), values irrelevant
            vv = QT.vec_from_json(c["objects"][key], 16)
            c["objects"][key] = QT.vec_to_json([QT.zred(x, pp) for x in vv])
    out.append(_ctl(pos, "SA", "INCONCLUSIVE", "[BINDING]", m_sa))

    def m_sb(c):
        a, b = c["objects"]["theta"]["interval"]
        c["objects"]["theta"]["interval"] = [QT.q_to_str(-Fraction(b)), QT.q_to_str(-Fraction(a))]
    out.append(_ctl(pos, "SB", "INCONCLUSIVE", "[BINDING]", m_sb))

    def m_sc(c):
        k = "rarita-schwinger-off-slice/scripts/rs_model.py"
        h = c["input_hashes"][k]
        c["input_hashes"][k] = ("0" if h[0] != "0" else "1") + h[1:]
    out.append(_ctl(pos, "SC", "ERROR", "input hash mismatch", m_sc))

    def m_sd(c):
        k = "G5-B03-reduction-LP-C1L"
        h = c["objects"]["dependency_hashes"][k]
        c["objects"]["dependency_hashes"][k] = ("0" if h[0] != "0" else "1") + h[1:]
    out.append(_ctl(pos, "SD", "INCONCLUSIVE", "[BINDING]", m_sd))

    # SE: w + n4 with L n4 = (0, 0, 0, c), c != 0
    n4 = _solve_last_row(Lm, K, p)
    if n4 is None:
        notes["SE"] = "NOT CONSTRUCTIBLE"
    else:
        def m_se(c, n4=n4):
            w, _ = _vec(c, "w")
            c["objects"]["w"] = QT.vec_to_json([K.red(QT.zadd(a, b)) for a, b in zip(w, n4)])
        out.append(_ctl(pos, "SE", "REFUTED", "[CHAIN-b]", m_se))

    # SF: w := d0^{-1} w modulo p (generator inverts; the checker never does)
    d0 = K.red(D["d0"])
    if K.is_zero(QT.zsub(d0, QT.zconst((Fraction(1), Fraction(0))))):
        notes["SF"] = "NOT CONSTRUCTIBLE: d0 == 1 modulo p"
    else:
        d0i = K.inv(d0)

        def m_sf(c, d0i=d0i):
            w, _ = _vec(c, "w")
            c["objects"]["w"] = QT.vec_to_json([K.mul(x, d0i) for x in w])
        out.append(_ctl(pos, "SF", "REFUTED", "[CHAIN-c]", m_sf))

    # SG: B45 for pi' = 1/3 with objects.point.pip := 1/2 (claim_id still says 1_3)
    def m_sg(c):
        c["objects"]["point"]["pip"] = "1/2"
    c_sg = _ctl(s45, "SG", "INCONCLUSIVE", "[BINDING]", m_sg)
    c_sg["claim_id"] = f"G5-B45-structure-piprime-1_3-NEG-SG-tau={TAU0}"
    out.append(c_sg)

    # SH: B43 without the j = 3 rank certificate
    def m_sh(c):
        c["objects"]["rank_certificates"] = [r for r in c["objects"]["rank_certificates"] if r["j"] != 3]
        c["objects"]["claimed_dims"] = c["objects"]["claimed_dims"][:2]
    out.append(_ctl(s43, "SH", "INCONCLUSIVE", "[STRUCTURE]", m_sh))
    return out, notes


def _solve_last_row(Lm, K, p):
    """x with L x = (0, 0, 0, 1) (L constant, rank 4), using the 4 pivot columns of L."""
    rows = [[K.red(e) for e in row] for row in Lm]
    _, piv = GEN.rref(rows, K)
    if len(piv) != 4:
        return None
    A = [[rows[i][j] for j in piv] + [QT.zconst((Fraction(1 if i == 3 else 0), Fraction(0)))] for i in range(4)]
    R, pv = GEN.rref(A, K)
    if pv != [0, 1, 2, 3]:
        return None
    x = [QT.ZERO] * 16
    for i, j in enumerate(piv):
        x[j] = R[i][4]
    return x


def _o5r(pos):
    """J = the half of I = [lo, hi] that does not contain theta*, split at the first of mid, (lo + 2 hi)/3 where
    f_theta is nonzero (exact signs).  The checker must refuse to certify d0 != 0 from it."""
    th = pos["objects"]["theta"]
    f = QT.qpoly_from_json(th["f_theta"])
    lo, hi = (Fraction(x) for x in th["interval"])
    for m in ((lo + hi) / 2, (lo + 2 * hi) / 3):
        sm = UP.ev(f, m)
        if sm != 0:
            break
    else:
        raise RuntimeError("O5R: no split point")
    root_left = (UP.ev(f, lo) > 0) != (sm > 0)           # sign change on [lo, m]: theta* in (lo, m)
    J = (m, hi) if root_left else (lo, m)

    def mut(c):
        c["objects"]["nonzero_proofs"] = {"d0": {"interval": [QT.q_to_str(J[0]), QT.q_to_str(J[1])],
                                                 "max_refine": int(th["max_refine"])}}
    return _ctl(pos, "O5R", "INCONCLUSIVE", "[NONZERO-d0]", mut)


def _o5(positives, cert_dir):
    """O5 on the first registered point where it is constructible: J = a sub-interval of I containing theta*
    on which the enclosure of Re d0 (and Im d0) contains 0, with max_refine 0.  Searches J = I first."""
    for tau_s in CK.REGISTERED_TAUS:
        pos = next(c for c in positives if c["claim_id"] == f"G5-B42-explicit-chain-tau={tau_s}")
        th = pos["objects"]["theta"]
        p = QT.qpoly_from_json(th["p"])
        lo, hi = (Fraction(x) for x in th["interval"])
        model = pos["objects"]["model"]
        from gen43_trackb.mv import g5 as G
        Mo = G.model("ray", Fraction(model["b1"]), Fraction(model["b2"]), Fraction(model["m2"]))
        d0 = QT.zred(QT.to_theta(Mo.to_ray(Mo.d0_base), Fraction(pos["objects"]["point"]["w"])), p)
        e = QT.ciev(d0, QT.Iv(lo, hi))
        if e.re.has_zero() and e.im.has_zero():
            def m(c, lo=lo, hi=hi):
                c["objects"]["nonzero_proofs"] = {"d0": {"interval": [QT.q_to_str(lo), QT.q_to_str(hi)],
                                                         "max_refine": 0}}
            return _ctl(pos, "O5", "INCONCLUSIVE", "[NONZERO-d0]", m)
    return None

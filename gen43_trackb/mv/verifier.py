"""M-V: the exact certificate verifier (the only proof authority, §4).

Exact arithmetic only: rationals, exact rational intervals, QSQRT, AEVAL dynamic
evaluation, CFIELD with an accepted irreducibility certificate.  It imports no Arb,
mpmath, python-flint or generator code.  A floating-point value is never accepted.

verify(cert)      -> verifier output for one certificate (dict, canonical-JSON ready). DEPENDENCY-SAFE (B6.6): a
                     certificate that declares depends_on is never returned CERTIFIED by verify() alone, because its
                     dependencies are not checked here; it is returned INCONCLUSIVE with that reason. Use
                     verify_batch / verify_all for dependency-aware verdicts.
verify_one(cert)  -> the single-certificate check itself (handler + M0 binding), with depends_on NOT resolved. Used by
                     verify_batch and by the negative controls; its CERTIFIED means "this certificate's own checks
                     pass", not "the claim is established".
verify_all(certs) -> outputs for a batch, applying the depends_on / domain rule

Verdict meaning (B6.6, documentation): CERTIFIED = every check stated by the certificate was proven; REFUTED = a
statement made by the certificate itself is false (a claimed identity, or a claimed sub-proof such as "R > 0 on the
box" with an exact witness) -- this refutes the CERTIFICATE, not necessarily the underlying mathematical property,
which may still hold by another argument; INCONCLUSIVE = not proven (method limit, unbound inputs, unchecked
dependencies); ERROR = malformed input or internal failure.
"""
from fractions import Fraction

from .. import canon
from . import poly as P
from .aeval import AEval, AEvalError, check_generator
from .boxcheck import (CONTAINED, FAILED, box_from_json, check_tiling, contain_poly_box,
                       contain_rational_box, prove_nonneg)
from .interval import Iv
from .irreducible import check as irr_check
from .krawczyk import run as krawczyk_run
from .linalg import det_bareiss, inverse_norm_bound, rank_aeval, rank_q
from .mpoly import MPoly
from .numth import Inconclusive
from . import qsqrt as QS

import re as _re

VERIFIER_VERSION = "gen43-mv/0.7.3-B6.6"
SCHEMA = "gen43-cert/1"
REQUIRED = ("schema_version", "claim_id", "claim_type", "system", "coefficient_representation", "objects")
SYSTEMS = ("G-5", "R-4", "synthetic")
ENCLOSURE_BITS = 64


class Verdict(Exception):
    def __init__(self, verdict, reason, details=None):
        super().__init__(reason)
        self.verdict, self.reason, self.details = verdict, reason, details or {}


def F(x):
    return canon.str_to_frac(x)


MAX_DEPTH_CAP = 24          # R1 D12: subdivision depth cap
BITS_MIN, BITS_MAX = 1, 4096  # R1 D12: enclosure precision bounds
KRAWCZYK_VOCAB = ("K-Y", "K-EX", "K-UN", "K-RG")


def _int(x, what, lo=None, hi=None):
    """Strict integer: rejects bool, float and strings (R1 D7/D8)."""
    if isinstance(x, bool) or not isinstance(x, int):
        raise Verdict("ERROR", f"{what} must be an integer")
    if (lo is not None and x < lo) or (hi is not None and x > hi):
        raise Verdict("ERROR", f"{what} out of range")
    return x


def _pair(x, what):
    """Exactly two rational endpoints [a, b] (R2: extra or missing entries are not ignored)."""
    if not isinstance(x, list) or len(x) != 2:
        raise Verdict("ERROR", f"{what} must be a list of exactly two endpoints")
    return F(x[0]), F(x[1])


def _nonempty_list(x, what):
    """Evidence-bearing collection: must be a non-empty list (R2 vacuity audit)."""
    if not isinstance(x, list) or not x:
        raise Verdict("ERROR", f"{what} must be a non-empty list")
    return x


def _depth(o, default):
    return _int(o.get("max_depth", default), "max_depth", 0, MAX_DEPTH_CAP)


def _rect(M, what):
    """Matrix must be a non-empty list of equal-length non-empty rows (R1 D5)."""
    if not isinstance(M, list) or not M or not all(isinstance(r, list) for r in M):
        raise Verdict("ERROR", f"{what} must be a non-empty list of rows")
    w = len(M[0])
    if w == 0 or any(len(r) != w for r in M):
        raise Verdict("ERROR", f"{what} is ragged or has empty rows")
    return len(M), w


# ---------------- representations ----------------
class Rep:
    """Parsed coefficient_representation."""

    def __init__(self, obj):
        self.obj = obj
        self.type = obj.get("type")
        self.ae = None
        self.d = None
        self.irr = None
        if self.type == "QQ":
            pass
        elif self.type == "QSQRT":
            try:
                self.d = QS.check_canonical(obj.get("d"))
            except QS.QSqrtError as e:
                raise Verdict("ERROR", f"invalid QSQRT representation: {e}")
        elif self.type == "AEVAL":
            self.ae = self._mk(obj.get("p"), obj.get("interval"))
        elif self.type == "QQI":
            pass  # Stage B: Gaussian rationals Q(i); identities checked on real and imaginary parts; g5_* claims only
        elif self.type == "CFIELD":
            q = P.from_json(obj.get("q", []))
            v, det = irr_check(q, obj.get("irreducibility", {}))
            self.irr = {"verdict": v, "detail": det}
            if v != "CERTIFIED":
                raise Verdict("INCONCLUSIVE" if v != "REFUTED" else "REFUTED",
                              "CFIELD irreducibility certificate not accepted; not a field",
                              {"irreducibility": self.irr})
            self.ae = self._mk(obj.get("q"), obj.get("interval"))
        else:
            raise Verdict("ERROR", f"unknown coefficient_representation {self.type!r}")

    @staticmethod
    def _mk(p, interval):
        a, b = _pair(interval, "isolating interval")
        try:
            return AEval(P.from_json(p), a, b)
        except (AEvalError, TypeError, IndexError, ValueError) as e:
            raise Verdict("ERROR", f"invalid algebraic representation: {e}")

    # element helpers
    def sign(self, el):
        if self.type == "QQ":
            v = F(el)
            return (v > 0) - (v < 0)
        if self.type == "QSQRT":
            return QS.sign(F(el["a"]), F(el["b"]), self.d)
        return self.ae.sign(P.from_json(el))

    def minus_rational(self, el, r):
        r = Fraction(r)
        if self.type == "QQ":
            return canon.frac_to_str(F(el) - r)
        if self.type == "QSQRT":
            return {"a": canon.frac_to_str(F(el["a"]) - r), "b": el["b"]}
        return P.to_json(P.sub(P.from_json(el), (r,)))

    def rational_minus(self, r, el):
        r = Fraction(r)
        if self.type == "QQ":
            return canon.frac_to_str(r - F(el))
        if self.type == "QSQRT":
            return {"a": canon.frac_to_str(r - F(el["a"])), "b": canon.frac_to_str(-F(el["b"]))}
        return P.to_json(P.sub((r,), P.from_json(el)))

    def enclose(self, el, bits=ENCLOSURE_BITS):
        if self.type == "QQ":
            return Iv(F(el))
        if self.type == "QSQRT":
            return QS.enclose(F(el["a"]), F(el["b"]), self.d, bits)
        return self.ae.enclose(P.from_json(el), Fraction(1, 2 ** bits))

    def evidence(self):
        out = {"type": self.type}
        if self.ae is not None:
            out["aeval"] = self.ae.evidence()
        if self.irr is not None:
            out["irreducibility"] = self.irr
        if self.d is not None:
            out["d"] = self.d
        return out


def _const_enclosures(consts):
    """Certified rational enclosures for algebraic constants (each with its own representation)."""
    out = []
    for c in consts or []:
        rep = Rep(c["representation"])
        out.append(rep.enclose(c["element"], _int(c.get("bits", ENCLOSURE_BITS), "bits", BITS_MIN, BITS_MAX)))
    return out


def _mpoly(obj):
    try:
        return MPoly.from_json(obj)
    except (KeyError, ValueError, TypeError) as e:
        raise Verdict("ERROR", f"invalid polynomial: {e}")


def _box(obj):
    try:
        return box_from_json(obj)
    except (ValueError, TypeError) as e:
        raise Verdict("ERROR", f"invalid box: {e}")


def _check_ineqs(ineqs, lo, hi):
    """Downstream inequalities on the (already contained) rational endpoints."""
    ops = {">": lambda a, b: a > b, ">=": lambda a, b: a >= b, "<": lambda a, b: a < b, "<=": lambda a, b: a <= b}
    if ineqs is not None and not isinstance(ineqs, list):
        raise Verdict("ERROR", "inequalities must be a list")
    for q in ineqs or []:
        if not isinstance(q, dict) or q.get("bound") not in ("lo", "hi") or q.get("op") not in ops:  # R1 D9
            raise Verdict("ERROR", "inequality needs bound in {lo, hi} and op in {>, >=, <, <=}")
        v = lo if q["bound"] == "lo" else hi
        if not ops[q["op"]](v, F(q["value"])):
            raise Verdict("REFUTED", f"downstream inequality {q['bound']} {q['op']} {q['value']} fails")


# ---------------- claim handlers ----------------
def h_poly_identity(c, rep):
    o = c["objects"]
    lhs = _mpoly(o["lhs"])
    if "rhs_product" in o:
        fs = [_mpoly(f) for f in _nonempty_list(o["rhs_product"], "rhs_product")]
        rhs = fs[0]
        for f in fs[1:]:
            rhs = rhs * f
    else:
        rhs = _mpoly(o["rhs"])
    if lhs.n != rhs.n:
        raise Verdict("ERROR", "variable count mismatch")
    if (lhs - rhs).is_zero():
        return "CERTIFIED", "exact polynomial identity", {}
    return "REFUTED", "lhs - rhs is not the zero polynomial", {}


def _sign_on_box(p, box, sign, o):
    if p.n != len(box):
        raise Verdict("ERROR", "box dimension does not match polynomial")
    if sign not in (">=0", ">0", "<=0", "<0"):  # R1: an unknown sign string was silently read as "<=0"
        raise Verdict("ERROR", "sign must be one of >=0, >0, <=0, <0")
    strict = sign in (">0", "<0")
    q = p if sign in (">=0", ">0") else -p
    leaves = [_box(b) for b in _nonempty_list(o["subdivision"], "subdivision")] if "subdivision" in o else None
    return prove_nonneg(q, box, strict=strict, leaves=leaves, max_depth=_depth(o, 0))


def h_poly_sign_on_box(c, rep):
    o = c["objects"]
    p, box = _mpoly(o["poly"]), _box(c["domain"])
    r, info = _sign_on_box(p, box, o["sign"], o)
    if r == "PROVEN":
        return "CERTIFIED", f"polynomial {o['sign']} on the whole box (Bernstein)", info
    if r == "REFUTED":
        return "REFUTED", "counterexample point", info
    return "INCONCLUSIVE", "not proven", info


def h_enclosure_box(c, rep):
    o = c["objects"]
    box = _box(c["domain"])
    enc = c.get("enclosures") or []
    if len(enc) != 1:
        raise Verdict("ERROR", "enclosure_box needs exactly one enclosure")
    lo, hi = F(enc[0]["lo"]), F(enc[0]["hi"])
    leaves = [_box(b) for b in _nonempty_list(o["subdivision"], "subdivision")] if "subdivision" in o else None
    md = _depth(o, 0)
    if "poly" in o:
        st, info = contain_poly_box(_mpoly(o["poly"]), box, lo, hi, leaves, md)
    else:
        st, info = contain_rational_box(_mpoly(o["num"]), _mpoly(o["den"]), box, lo, hi,
                                        int(o.get("den_sign", 0)), F(o.get("delta", "0")), leaves, md)
    if st == FAILED:
        raise Verdict("REFUTED", "CONTAINMENT FAILED", info)
    if st != CONTAINED:
        raise Verdict("INCONCLUSIVE", "CONTAINMENT NOT PROVEN", info)
    _check_ineqs(c.get("inequalities"), lo, hi)
    return "CERTIFIED", "enclosure contained (verified by M-V) and downstream inequalities hold", info


def h_algebraic_sign(c, rep):
    o = c["objects"]
    s = rep.sign(o["element"])
    got = {0: "ZERO", 1: "POSITIVE", -1: "NEGATIVE"}[s]
    if got == o["claimed"]:
        return "CERTIFIED", f"exact sign {got}", {"representation": rep.evidence()}
    return "REFUTED", f"exact sign is {got}, claimed {o['claimed']}", {"representation": rep.evidence()}


def h_algebraic_enclosure(c, rep):
    o = c["objects"]
    enc = c.get("enclosures") or []
    if len(enc) != 1:
        raise Verdict("ERROR", "needs exactly one enclosure")
    lo, hi = F(enc[0]["lo"]), F(enc[0]["hi"])
    if rep.sign(rep.minus_rational(o["element"], lo)) < 0 or rep.sign(rep.rational_minus(hi, o["element"])) < 0:
        raise Verdict("REFUTED", "CONTAINMENT FAILED", {"representation": rep.evidence()})
    _check_ineqs(c.get("inequalities"), lo, hi)
    return "CERTIFIED", "point value contained (exact sign decisions)", {"representation": rep.evidence()}


def h_algebraic_generators(c, rep):
    if rep.type not in ("AEVAL", "CFIELD"):
        raise Verdict("ERROR", "generators need an AEVAL or CFIELD representation")
    res = []
    gens = _nonempty_list(c["objects"].get("generators"), "generators")  # R2 F3: no vacuous certification
    for g in gens:
        if not isinstance(g, dict) or any(k not in g for k in ("h", "p", "interval")):
            raise Verdict("ERROR", "each generator needs h, p and interval")
        a_i, b_i = _pair(g["interval"], "generator interval")
        ok, why = check_generator(rep.ae, P.from_json(g["h"]), P.from_json(g["p"]), a_i, b_i)
        res.append({"name": g.get("name", ""), "ok": ok, "detail": why})
        if not ok:
            return "REFUTED", f"generator {g.get('name', '')}: {why}", {"generators": res}
    return "CERTIFIED", "every generator h_i(theta) is the intended root of p_i", {"generators": res, "representation": rep.evidence()}


def h_minpoly(c, rep):
    """Field-level claim: q is the minimal polynomial of theta (only via CFIELD)."""
    if rep.type != "CFIELD":
        return "INCONCLUSIVE", "field-level claim needs CFIELD with an accepted irreducibility certificate", {}
    return "CERTIFIED", "q irreducible (certificate accepted) and has theta as its isolated root", {"representation": rep.evidence()}


def h_qsqrt_normalize(c, rep):
    o = c["objects"]
    try:
        res = QS.normalize(F(o["radicand"]))
    except QS.QSqrtError as e:
        return "REFUTED", f"radicand rejected: {e}", {}
    cl = o["claimed"]
    if res[0] == "QQ":
        ok = cl.get("type") == "QQ" and F(cl["value"]) == res[1]
        why = "radicand is a rational square: value is QQ" + ("" if ok else f"; claim {cl} rejected")
        return ("CERTIFIED" if ok else "REFUTED"), why, {"normalized": {"type": "QQ", "value": canon.frac_to_str(res[1])}}
    ok = cl.get("type") == "QSQRT" and cl.get("d") == res[1] and F(cl["factor"]) == res[2]
    norm = {"type": "QSQRT", "d": res[1], "factor": canon.frac_to_str(res[2])}
    return ("CERTIFIED" if ok else "REFUTED"), ("canonical form matches" if ok else "claimed form is not canonical"), {"normalized": norm}


def h_rank_exact(c, rep):
    o = c["objects"]
    _rect(o.get("matrix"), "matrix")
    claimed = _int(o.get("claimed_rank"), "claimed_rank", 0)
    if rep.type == "QQ":
        r = rank_q([[F(x) for x in row] for row in o["matrix"]])
    elif rep.type in ("AEVAL", "CFIELD"):
        r = rank_aeval([[P.from_json(x) for x in row] for row in o["matrix"]], rep.ae)
    else:
        raise Verdict("ERROR", "rank_exact supports QQ, AEVAL, CFIELD")
    ok = r == claimed
    return ("CERTIFIED" if ok else "REFUTED"), f"exact rank {r}", {"rank": r}


def h_tiling(c, rep):
    ok, why = check_tiling(_box(c["domain"]), [_box(b) for b in _nonempty_list(c["objects"].get("leaves"), "leaves")])
    return ("CERTIFIED" if ok else "REFUTED"), why, {}


def h_krawczyk(c, rep):
    o = c["objects"]
    # Finding 1 (R1): validate the requested sub-claims before any computation.
    if "claims" in o:
        claims = o["claims"]
        if not isinstance(claims, list) or not claims:
            raise Verdict("ERROR", "claims must be a non-empty list")
        if any(not isinstance(k, str) or k not in KRAWCZYK_VOCAB for k in claims):
            raise Verdict("ERROR", f"unknown Krawczyk sub-claim; allowed {list(KRAWCZYK_VOCAB)}")
        if len(set(claims)) != len(claims):
            raise Verdict("ERROR", "duplicate Krawczyk sub-claim")
    else:
        claims = list(KRAWCZYK_VOCAB)  # explicit default: all four
    n = _int(o.get("unknowns"), "unknowns", 1)
    Fs = [_mpoly(f) for f in o["F"]]
    consts = _const_enclosures(o.get("constants"))
    if any(f.n != n + len(consts) for f in Fs):
        raise Verdict("ERROR", "F must have unknowns + constants variables")
    X = _box(o["X"])
    _rect(o.get("Y"), "Y")
    res = krawczyk_run(Fs, n, X, [F(x) for x in o["x_tilde"]], [[F(v) for v in r] for r in o["Y"]], consts, claims)
    if "ERROR" in res:
        raise Verdict("ERROR", res["ERROR"])
    # optional generator-claimed K(X): accepted only if M-V's own K(X) lies inside it
    if o.get("claimed_K"):
        cl = _box(o["claimed_K"])
        own = _box(res["_data"]["K"])
        if not all(a.subset(b) for a, b in zip(own, cl)):
            raise Verdict("REFUTED", "CONTAINMENT FAILED", {"which": "claimed K(X)"})
    sub = {k: v for k, v in res.items() if k != "_data"}
    if set(sub) != set(claims):  # every requested sub-claim must have been evaluated
        raise Verdict("ERROR", "internal: evaluated sub-claims differ from requested")
    overall = "CERTIFIED" if all(sub[k]["verdict"] == "CERTIFIED" for k in claims) else "INCONCLUSIVE"
    return overall, "Krawczyk sub-claims reported separately", {"subclaims": sub, "requested": claims, "data": res["_data"]}


def h_crossing_1d(c, rep):
    """n = 1 route: C-EX (exact/enclosed endpoint sign change), C-UN and C-TR
    (derivative enclosure over [s0, s1] x constant enclosures excludes 0)."""
    o = c["objects"]
    phi = _mpoly(o["phi"])
    consts = _const_enclosures(o.get("constants"))
    if phi.n != 1 + len(consts):
        raise Verdict("ERROR", "phi must have 1 + constants variables")
    s0, s1 = _pair(o.get("interval"), "crossing interval")
    if not s0 < s1:
        raise Verdict("ERROR", "interval needs s0 < s1")
    md = _depth(o, 6)

    def sign_over(p, box):
        for sg, strict in ((">0", True), ("<0", True)):
            q = p if sg == ">0" else -p
            if prove_nonneg(q, box, strict=True, max_depth=md)[0] == "PROVEN":
                return 1 if sg == ">0" else -1
        return 0

    e0 = sign_over(phi, [Iv(s0)] + consts)
    e1 = sign_over(phi, [Iv(s1)] + consts)
    dphi = phi.deriv(0)
    ds = sign_over(dphi, [Iv(s0, s1)] + consts)
    sub = {
        "C-EX": {"verdict": "CERTIFIED" if e0 and e1 and e0 == -e1 else "INCONCLUSIVE", "endpoint_signs": [e0, e1]},
        "C-UN": {"verdict": "CERTIFIED" if ds else "INCONCLUSIVE", "derivative_sign": ds},
        "C-TR": {"verdict": "CERTIFIED" if ds else "INCONCLUSIVE", "derivative_sign": ds},
    }
    overall = "CERTIFIED" if all(v["verdict"] == "CERTIFIED" for v in sub.values()) else "INCONCLUSIVE"
    return overall, "existence, uniqueness and transversality reported separately", {"subclaims": sub}


def h_minor_nonzero_on_box(c, rep):
    o = c["objects"]
    nr, nc = _rect(o.get("matrix"), "matrix")
    M = [[_mpoly(x) for x in row] for row in o["matrix"]]
    rows, cols = _nonempty_list(o.get("rows"), "rows"), _nonempty_list(o.get("cols"), "cols")
    rows = [_int(i, "row index", 0, nr - 1) for i in rows]  # R1 D7: no negative / bool / out-of-range
    cols = [_int(j, "col index", 0, nc - 1) for j in cols]
    if len(rows) != len(cols) or not rows:
        raise Verdict("ERROR", "minor must be square and nonempty")
    if len(set(rows)) != len(rows) or len(set(cols)) != len(cols):
        raise Verdict("ERROR", "minor indices must be distinct")
    if o.get("sign") not in (">0", "<0"):
        raise Verdict("ERROR", "nonvanishing needs a strict sign")
    sub = [[M[i][j] for j in cols] for i in rows]
    det = det_bareiss(sub)
    box = _box(c["domain"])
    r, info = _sign_on_box(det, box, o["sign"], o)
    if r == "PROVEN":
        return "CERTIFIED", f"minor (fixed indices) {o['sign']} on the whole box", info
    if r == "REFUTED":
        return "REFUTED", "minor fails the sign at a point of the box", info
    return "INCONCLUSIVE", "minor sign not proven on the whole box", info


def h_inverse_norm_on_box(c, rep):
    o = c["objects"]
    B = [[_mpoly(x) for x in row] for row in o["B"]]
    R = [[F(x) for x in row] for row in o["R"]]
    n = len(B)
    box = _box(c["domain"])
    if n == 0 or any(len(r) != n for r in B) or len(R) != n or any(len(r) != n for r in R):
        raise Verdict("ERROR", "B and R must be square of the same size")
    if any(e.n != len(box) for r in B for e in r):
        raise Verdict("ERROR", "box dimension does not match B")
    beta = inverse_norm_bound(R, B, box)
    ok = beta < 1
    return ("CERTIFIED" if ok else "INCONCLUSIVE"), f"sup ||I - R B|| <= {beta}", {"beta": canon.frac_to_str(beta)}


def h_q_slice(c, rep):
    """Independent check of an M1 slice-oracle output: q = +sqrt(2 lam2 / 3) * m."""
    o = c["objects"]
    lam2, m = F(o["lam2"]), F(o["m"])
    if not (0 < lam2 < 1) or m <= 0:
        raise Verdict("ERROR", "declared domain: 0 < lam2 < 1, m > 0")
    q = o["q"]
    target = Fraction(2, 3) * lam2 * m * m  # q^2 must equal this, q > 0
    if q["type"] == "QQ":
        v = F(q["value"])
        ok = v > 0 and v * v == target
    elif q["type"] == "QSQRT":
        d = QS.check_canonical(q["d"])
        fac = F(q["factor"])  # q = fac * sqrt(d)
        ok = fac > 0 and fac * fac * d == target
    else:
        raise Verdict("ERROR", "q must be QQ or QSQRT")
    if o.get("branch") != "lam=+sqrt(lam2)":
        raise Verdict("ERROR", "branch must be declared lam=+sqrt(lam2)")
    return ("CERTIFIED" if ok else "REFUTED"), ("q^2 = 2 lam2 m^2 / 3 and q > 0" if ok else "q does not match the declared formula"), {}


HANDLERS = {
    "poly_identity": h_poly_identity,
    "poly_sign_on_box": h_poly_sign_on_box,
    "enclosure_box": h_enclosure_box,
    "algebraic_sign": h_algebraic_sign,
    "algebraic_enclosure": h_algebraic_enclosure,
    "algebraic_generators": h_algebraic_generators,
    "minpoly": h_minpoly,
    "qsqrt_normalize": h_qsqrt_normalize,
    "rank_exact": h_rank_exact,
    "tiling": h_tiling,
    "krawczyk": h_krawczyk,
    "crossing_1d": h_crossing_1d,
    "minor_nonzero_on_box": h_minor_nonzero_on_box,
    "inverse_norm_on_box": h_inverse_norm_on_box,
    "q_slice": h_q_slice,
}

from .g5_claims import HANDLERS as _G5_HANDLERS, G5Error  # noqa: E402  (Stage B)
HANDLERS.update(_G5_HANDLERS)
from .g5_claims_b3 import HANDLERS_B3 as _G5_B3  # noqa: E402  (Stage B revision B3)
HANDLERS.update(_G5_B3)
from .g5_claims_b4 import HANDLERS_B4 as _G5_B4  # noqa: E402  (Stage B revision B4)
HANDLERS.update(_G5_B4)
from .g5_claims_b5 import HANDLERS_B5 as _G5_B5  # noqa: E402  (Stage B revision B5)
HANDLERS.update(_G5_B5)
from .g5_claims_b6 import HANDLERS_B6 as _G5_B6  # noqa: E402  (Stage B revision B6)
HANDLERS.update(_G5_B6)


HEX64_RE = _re.compile(r"[0-9a-f]{64}")


def _check_m0_record(rec):
    """An M0 verified-input record: {entry name: 64-hex sha256}, non-empty."""
    if not isinstance(rec, dict) or not rec:
        raise ValueError("M0 verified-input record must be a non-empty dict")
    for k, v in rec.items():
        if not isinstance(k, str) or not k or not isinstance(v, str) or not HEX64_RE.fullmatch(v):
            raise ValueError("M0 verified-input record must map names to 64-hex sha256")
    return rec


def _bind_inputs(cert, verdict, reason, details, verified_inputs):
    """Stage B B1: bind a certificate's input_hashes to M0's verified record.

    - malformed input_hashes                     -> ERROR
    - name not in the M0 record, or digest differs -> ERROR (input hash mismatch)
    - every entry present and equal               -> status VERIFIED
    - no M0 record supplied                       -> NOT VERIFIED
    - system G-5: input_hashes must be non-empty AND VERIFIED, else a CERTIFIED verdict
      is lowered to INCONCLUSIVE (a G-5 claim must say which frozen bytes it used)."""
    ih = cert.get("input_hashes") if isinstance(cert, dict) else None
    system = cert.get("system") if isinstance(cert, dict) else None
    if ih is None or ih == {}:
        status = "NONE"
    elif not isinstance(ih, dict) or any(not isinstance(k, str) or not k or not isinstance(v, str)
                                         or not HEX64_RE.fullmatch(v) for k, v in ih.items()):
        return "ERROR", "malformed input_hashes (name -> 64-hex sha256)", {}, "MALFORMED"
    elif verified_inputs is None:
        status = "NOT VERIFIED (no M0 record supplied)"
    else:
        for k, v in sorted(ih.items()):
            if k not in verified_inputs:
                return "ERROR", f"input_hashes names {k!r}, which is not in the M0 verified record", {}, "MISMATCH"
            if verified_inputs[k] != v:
                return "ERROR", f"input hash mismatch for {k!r} (certificate vs M0 record)", {}, "MISMATCH"
        status = "VERIFIED against M0 record"
    if system == "G-5" and status != "VERIFIED against M0 record" and verdict == "CERTIFIED":
        verdict, reason = "INCONCLUSIVE", f"G-5 claim not bound to M0-verified inputs ({status}); underlying check: {reason}"
    return verdict, reason, details, status


def _bound_bytes(cert, verified_inputs, input_bytes):
    """Only bytes that are named in this certificate's input_hashes AND whose SHA-256 equals both the
    certificate's digest and the M0 record are handed to a handler."""
    if not input_bytes or not verified_inputs or not isinstance(cert.get("input_hashes"), dict):
        return None
    import hashlib
    out = {}
    for k, v in cert["input_hashes"].items():
        b = input_bytes.get(k)
        if b is not None and verified_inputs.get(k) == v and hashlib.sha256(b).hexdigest() == v:
            out[k] = b
    return out


_VERDICTS = ("CERTIFIED", "REFUTED", "INCONCLUSIVE", "ERROR")


def verify_one(cert, verified_inputs=None, input_bytes=None):
    """Single-certificate check; depends_on is NOT resolved (see module docstring). Prefer verify_batch."""
    cid = cert.get("claim_id", "?") if isinstance(cert, dict) else "?"
    try:
        csha = canon.sha256_bytes(canon.to_bytes(cert))
    except canon.CanonError:
        csha = None
    base = {"claim_id": cid, "certificate_sha256": csha, "verifier_version": VERIFIER_VERSION}
    try:
        canon._check(cert)
        for k in REQUIRED:
            if k not in cert:
                raise Verdict("ERROR", f"missing field {k}")
        if cert["schema_version"] != SCHEMA:
            raise Verdict("ERROR", "unknown schema_version")
        if cert["system"] not in SYSTEMS:
            raise Verdict("ERROR", "unknown system")
        h = HANDLERS.get(cert["claim_type"])
        if h is None:
            raise Verdict("ERROR", f"unknown claim_type {cert['claim_type']!r}")
        rep = Rep(cert["coefficient_representation"])
        is_g5 = cert["claim_type"].startswith("g5_")
        if is_g5 != (rep.type == "QQI"):
            raise Verdict("ERROR", "QQI representation is used exactly for g5_* claims")
        from . import g5_claims as _g5c
        _g5c.CONTEXT["input_bytes"] = _bound_bytes(cert, verified_inputs, input_bytes)
        try:
            verdict, reason, details = h(cert, rep)
        finally:
            _g5c.CONTEXT["input_bytes"] = None
    except Verdict as v:
        verdict, reason, details = v.verdict, v.reason, v.details
    except G5Error as v:
        verdict, reason, details = v.verdict, v.reason, v.details
    except Inconclusive as e:
        verdict, reason, details = "INCONCLUSIVE", str(e), {}
    except canon.CanonError as e:
        verdict, reason, details = "ERROR", f"non-canonical certificate: {e}", {}
    except (KeyError, TypeError, ValueError, ZeroDivisionError, ArithmeticError, AEvalError) as e:
        verdict, reason, details = "ERROR", f"{type(e).__name__}: {e}", {}
    except Exception as e:  # R1 D6: any unexpected failure is an ERROR, never a crash or a certification
        verdict, reason, details = "ERROR", f"unexpected {type(e).__name__}: {e}", {}
    if verdict not in _VERDICTS:  # B6.2: a handler bug returning an unknown verdict (e.g. a typo) is an ERROR
        verdict, reason, details = "ERROR", f"handler returned an unknown verdict {verdict!r}", {}
    if not isinstance(details, dict):
        details = {"raw_details": repr(details)[:200]}
    if verified_inputs is not None:
        try:
            _check_m0_record(verified_inputs)
        except ValueError as e:
            return {**base, "verdict": "ERROR", "reason": str(e), "details": {}, "input_hashes_status": "NO VALID M0 RECORD"}
    verdict, reason, details, ih_status = _bind_inputs(cert, verdict, reason, details, verified_inputs)
    return {**base, "verdict": verdict, "reason": reason, "details": details, "input_hashes_status": ih_status}


def verify(cert, verified_inputs=None, input_bytes=None):
    """Dependency-safe single verification (B6.6, review item C4-1): as verify_one, but a certificate with a
    non-empty depends_on is never reported CERTIFIED here, since its dependencies are not checked."""
    r = verify_one(cert, verified_inputs, input_bytes)
    deps = cert.get("depends_on") if isinstance(cert, dict) else None
    if r["verdict"] == "CERTIFIED" and isinstance(deps, list) and deps:
        r = {**r, "verdict": "INCONCLUSIVE",
             "reason": ("dependencies not checked by verify(): use verify_batch / verify_all (depends_on: "
                        + ", ".join(str(d) for d in deps) + "); own checks: " + r["reason"]),
             "details": {**r["details"], "own_checks_verdict": "CERTIFIED", "dependencies": "NOT CHECKED"}}
    return r


CLAIM_ID_RE = _re.compile(r"^[A-Za-z0-9][A-Za-z0-9._=/+:-]{0,199}$")


def _domain_contains(outer, inner):
    if outer is None:
        return True  # global (G) certificate
    if inner is None:
        return False
    a, b = box_from_json(outer), box_from_json(inner)
    return len(a) == len(b) and all(y.subset(x) for x, y in zip(a, b))


def verify_batch(certs, verified_inputs=None, input_bytes=None):
    """Batch verification (R1).

    1. Identifier contract, checked before any lookup is built: every certificate must be a
       dict with a claim_id matching CLAIM_ID_RE; ids must be unique ignoring case.
       Violations -> that certificate is ERROR and the batch status is FAIL.
    2. Each certificate is verified on its own (results keyed by input position, so no
       certificate can overwrite another's result or hash).
    3. depends_on: each entry must name a valid, unique certificate in the batch; cycles
       (including self-dependency) are rejected; dependency status is resolved transitively,
       so a claim is CERTIFIED only if its whole dependency closure is CERTIFIED and every
       direct dependency's domain contains this claim's domain.
    Returns {"batch_structure_status": "PASS" | "FAIL", "problems": [...], "results": [...],
             "mathematical_summary": {verdict: count}, "all_claims_certified": bool, "note": str}.
    """
    if not isinstance(certs, list):
        return {"batch_structure_status": "FAIL", "problems": [{"problem": "batch is not a list"}], "results": [],
                "mathematical_summary": {}, "all_claims_certified": False, "note": _BATCH_NOTE}
    n = len(certs)
    problems = []
    if n == 0:  # R2: an empty batch certifies nothing
        problems.append({"problem": "empty batch"})
    ids = [c.get("claim_id") if isinstance(c, dict) else None for c in certs]
    valid = [isinstance(x, str) and bool(CLAIM_ID_RE.match(x)) for x in ids]
    folded = {}
    for k, x in enumerate(ids):
        if valid[k]:
            folded.setdefault(x.casefold(), []).append(k)
    dup = {k for ks in folded.values() if len(ks) > 1 for k in ks}
    raw = []
    for k, c in enumerate(certs):
        r = verify_one(c, verified_inputs, input_bytes)  # always computed from this certificate alone
        if not valid[k]:
            r = {**r, "verdict": "ERROR", "reason": "missing or invalid claim_id"}
            problems.append({"index": k, "problem": "invalid claim_id"})
        elif k in dup:
            r = {**r, "verdict": "ERROR", "reason": f"duplicate claim_id {ids[k]!r} in batch (case-insensitive)"}
            problems.append({"index": k, "problem": "duplicate claim_id", "claim_id": ids[k]})
        r["batch_index"] = k
        raw.append(r)
    index = {ids[k]: k for k in range(n) if valid[k] and k not in dup}

    # dependency graph
    deps = {}
    for k, c in enumerate(certs):
        d = c.get("depends_on", []) if isinstance(c, dict) else []
        if d is None:
            d = []
        if not isinstance(d, list) or any(not isinstance(x, str) for x in d):
            deps[k] = None  # malformed
        else:
            deps[k] = d

    # cycle detection first (Tarjan SCC): members of a cycle, or self-dependent, are ERROR
    edges = {k: [index[d] for d in (deps[k] or []) if d in index] for k in range(n)}
    cyclic = set()
    idx, low, onstack, stack, counter = {}, {}, set(), [], [0]

    def strong(v):
        idx[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        onstack.add(v)
        for w in edges[v]:
            if w not in idx:
                strong(w)
                low[v] = min(low[v], low[w])
            elif w in onstack:
                low[v] = min(low[v], idx[w])
        if low[v] == idx[v]:
            comp = []
            while True:
                w = stack.pop()
                onstack.discard(w)
                comp.append(w)
                if w == v:
                    break
            if len(comp) > 1 or v in edges[v]:
                cyclic.update(comp)

    for v in range(n):
        if v not in idx:
            strong(v)

    state = {}

    def resolve(k):
        if k in state:
            return state[k]
        r = raw[k]
        out = (r["verdict"], r["reason"])
        if k in cyclic:
            out = ("ERROR", "circular depends_on")
        elif deps[k] is None:
            out = ("ERROR", "malformed depends_on")
        elif r["verdict"] == "CERTIFIED":
            for dep in deps[k]:
                if dep not in index:
                    out = (("ERROR", f"dependency {dep} is invalid or duplicated") if dep in ids
                           else ("INCONCLUSIVE", f"dependency {dep} missing"))
                    break
                jj = index[dep]
                dv, _ = resolve(jj)  # acyclic here: k is not in a cycle
                if dv != "CERTIFIED":
                    out = ("INCONCLUSIVE", f"dependency {dep} is {dv}")
                    break
                try:
                    contained = _domain_contains(certs[jj].get("domain"), certs[k].get("domain"))
                except Exception:
                    contained = False
                if not contained:
                    out = ("INCONCLUSIVE", f"dependency {dep} domain does not contain this claim's domain")
                    break
                why = _consumer_rule(certs[k], dep, certs[jj])
                if why is not None:
                    out = why
                    break
        state[k] = out
        return out

    results = []
    for k in range(n):
        v, why = resolve(k)
        r = dict(raw[k])
        r["verdict"], r["reason"] = v, why
        results.append(r)
        if k in cyclic:
            problems.append({"index": k, "problem": "circular depends_on"})
        elif deps[k] is None:
            problems.append({"index": k, "problem": "malformed depends_on"})
    status = "FAIL" if problems else "PASS"
    summary = {}
    for r in results:
        summary[r["verdict"]] = summary.get(r["verdict"], 0) + 1
    return {"batch_structure_status": status, "problems": problems, "results": results,
            "mathematical_summary": summary,
            "all_claims_certified": bool(results) and status == "PASS" and all(r["verdict"] == "CERTIFIED" for r in results),
            "note": _BATCH_NOTE}


_BATCH_NOTE = ("batch_structure_status concerns only the batch's form (ids present, valid, unique; depends_on "
               "well-formed and acyclic; batch non-empty). It says nothing about mathematics. Each claim's "
               "mathematical status is its own verdict; all_claims_certified is true only if the structure "
               "passes and every claim is CERTIFIED.")


def verify_all(certs, verified_inputs=None):
    """Compatibility wrapper: per-certificate results of verify_batch (same order as input)."""
    return verify_batch(certs, verified_inputs)["results"]


KRAWCZYK_NEEDS = {"existence": {"K-Y", "K-EX"}, "uniqueness": {"K-Y", "K-EX", "K-UN"}, "regularity": {"K-RG"}}


def _consumer_rule(consumer, dep_id, dep):
    """Stage B B1 consumer rules (acceptance record, carried item 3).

    A consumer that depends on a krawczyk or algebraic_generators certificate must say, in
    dependency_uses[dep_id], what it uses:
      krawczyk:  {"krawczyk": "existence" | "uniqueness" | "regularity"}; the dependency's
                 requested sub-claims must include the needed set (existence {K-Y, K-EX},
                 uniqueness {K-Y, K-EX, K-UN}, regularity {K-RG}).
      generators: {"generators": [name, ...]}; each name must occur exactly once among the
                 dependency's generators.
    Returns None if satisfied, else (verdict, reason)."""
    ctype = dep.get("claim_type")
    if ctype not in ("krawczyk", "algebraic_generators"):
        return None
    uses = consumer.get("dependency_uses", {})
    if not isinstance(uses, dict):
        return ("ERROR", "dependency_uses must be an object")
    u = uses.get(dep_id)
    if u is None:
        return ("INCONCLUSIVE", f"dependency {dep_id} is {ctype}; consumer must state what it uses (dependency_uses)")
    if not isinstance(u, dict):
        return ("ERROR", f"dependency_uses[{dep_id}] must be an object")
    if ctype == "krawczyk":
        need = KRAWCZYK_NEEDS.get(u.get("krawczyk"))
        if need is None:
            return ("ERROR", f"dependency_uses[{dep_id}].krawczyk must be one of {sorted(KRAWCZYK_NEEDS)}")
        o = dep.get("objects", {})
        requested = set(o["claims"]) if isinstance(o, dict) and "claims" in o else set(KRAWCZYK_VOCAB)
        if not need <= requested:
            return ("INCONCLUSIVE", f"dependency {dep_id} did not request {sorted(need - requested)}, needed for {u['krawczyk']}")
        return None
    names = u.get("generators")
    if not isinstance(names, list) or not names or any(not isinstance(x, str) or not x for x in names):
        return ("ERROR", f"dependency_uses[{dep_id}].generators must be a non-empty list of names")
    have = [g.get("name") for g in dep.get("objects", {}).get("generators", []) if isinstance(g, dict)]
    for x in names:
        if have.count(x) != 1:
            return ("INCONCLUSIVE", f"generator {x!r} is not present exactly once in dependency {dep_id}")
    return None

"""Sign of a polynomial on a rational box, tiling, and containment (§4B) for M-V.

Positivity uses the Bernstein range enclosure: over a box, a polynomial lies between the
minimum and maximum of its Bernstein coefficients.  Before that, exact values at the
corners and the centre are checked, so a false claim is REFUTED with a witness point
instead of merely failing to be proven.
"""
from fractions import Fraction

from .interval import Iv
from .mpoly import bernstein_coeffs, corner_values


def box_from_json(b):
    from ..canon import str_to_frac
    return [Iv(str_to_frac(lo), str_to_frac(hi)) for lo, hi in b]


def box_to_json(box):
    from ..canon import frac_to_str
    return [[frac_to_str(iv.lo), frac_to_str(iv.hi)] for iv in box]


def _bad(v, strict):
    return v <= 0 if strict else v < 0


def _bisect(box):
    widths = [iv.width() for iv in box]
    k = max(range(len(box)), key=lambda i: (widths[i], -i))
    m = box[k].mid()
    left, right = list(box), list(box)
    left[k], right[k] = Iv(box[k].lo, m), Iv(m, box[k].hi)
    return left, right


def prove_nonneg(p, box, strict=False, leaves=None, max_depth=0):
    """Prove p >= 0 (or > 0 if strict) on the whole box.

    Returns ("PROVEN", info) | ("REFUTED", witness) | ("UNPROVEN", info)."""
    if p.n != len(box):   # B6.6 (review item P2-4): never evaluate a polynomial on a box of another dimension
        raise ValueError(f"polynomial has {p.n} variables but the box has {len(box)}")
    if leaves is not None:
        ok, why = check_tiling(box, leaves)
        if not ok:
            return "UNPROVEN", {"reason": f"declared subdivision invalid: {why}"}
        work = [(lf, 0) for lf in leaves]
    else:
        work = [(box, 0)]
    proven = 0
    unproven = None
    while work:
        b, depth = work.pop()
        for pt, v in corner_values(p, b) + [(tuple(iv.mid() for iv in b), p.ev([iv.mid() for iv in b]))]:
            if _bad(v, strict):
                return "REFUTED", {"point": [str(x) for x in pt], "value": str(v)}
        coeffs, _ = bernstein_coeffs(p, b)
        mn = min(coeffs.values())
        if (mn > 0) if strict else (mn >= 0):
            proven += 1
            continue
        if depth < max_depth:
            l, r = _bisect(b)
            work += [(l, depth + 1), (r, depth + 1)]
            continue
        # keep searching the remaining boxes for a counterexample before giving up
        if unproven is None:
            unproven = {"reason": "Bernstein minimum not of required sign at max depth",
                        "box": box_to_json(b), "bernstein_min": str(mn)}
    if unproven is not None:
        return "UNPROVEN", unproven
    return "PROVEN", {"leaves_proven": proven}


def check_tiling(rect, leaves):
    """Exact check that closed boxes `leaves` tile `rect`: containment, pairwise disjoint
    interiors, and equal total volume (rect and leaves nondegenerate)."""
    def vol(b):
        v = Fraction(1)
        for iv in b:
            v *= iv.width()
        return v
    if any(iv.width() == 0 for iv in rect):
        return False, "rectangle is degenerate"
    for i, lf in enumerate(leaves):
        if len(lf) != len(rect):
            return False, f"leaf {i} has wrong dimension"
        if any(iv.width() == 0 for iv in lf):
            return False, f"leaf {i} is degenerate"
        if not all(a.subset(r) for a, r in zip(lf, rect)):
            return False, f"leaf {i} not inside rectangle"
    for i in range(len(leaves)):
        for j in range(i + 1, len(leaves)):
            if all(max(a.lo, b.lo) < min(a.hi, b.hi) for a, b in zip(leaves[i], leaves[j])):
                return False, f"leaves {i} and {j} overlap"
    if sum(vol(lf) for lf in leaves) != vol(rect):
        return False, "leaves do not cover the rectangle (gap)"
    return True, "ok"


# ---------------- containment (§4B) ----------------
CONTAINED, FAILED, NOT_PROVEN = "CONTAINED", "CONTAINMENT FAILED", "CONTAINMENT NOT PROVEN"


def contain_poly_box(p, box, lo, hi, leaves=None, max_depth=0):
    """(b): prove lo <= p(x) <= hi for all x in box."""
    r1 = prove_nonneg(p - lo, box, leaves=leaves, max_depth=max_depth)
    if r1[0] == "REFUTED":
        return FAILED, {"side": "lower", **r1[1]}
    r2 = prove_nonneg(hi - p, box, leaves=leaves, max_depth=max_depth)
    if r2[0] == "REFUTED":
        return FAILED, {"side": "upper", **r2[1]}
    if r1[0] == r2[0] == "PROVEN":
        return CONTAINED, {}
    return NOT_PROVEN, {"lower": r1[1], "upper": r2[1]}


def contain_rational_box(N, D, box, lo, hi, den_sign, delta, leaves=None, max_depth=0):
    """(c): certify |D| >= delta > 0 on the box with the declared sign, normalize to D > 0,
    then prove N - lo*D >= 0 and hi*D - N >= 0."""
    delta = Fraction(delta)
    if delta <= 0:
        return NOT_PROVEN, {"reason": "delta must be > 0"}
    if den_sign not in (1, -1):
        return NOT_PROVEN, {"reason": "denominator sign must be declared"}
    if den_sign == -1:
        N, D = -N, -D
    r = prove_nonneg(D - delta, box, leaves=leaves, max_depth=max_depth)
    if r[0] != "PROVEN":
        return (FAILED if r[0] == "REFUTED" else NOT_PROVEN), {"denominator": r[1]}
    r1 = prove_nonneg(N - D * lo, box, leaves=leaves, max_depth=max_depth)
    r2 = prove_nonneg(D * hi - N, box, leaves=leaves, max_depth=max_depth)
    if "REFUTED" in (r1[0], r2[0]):
        return FAILED, {"lower": r1[1], "upper": r2[1]}
    if r1[0] == r2[0] == "PROVEN":
        return CONTAINED, {"normalized_denominator_sign": den_sign}
    return NOT_PROVEN, {"lower": r1[1], "upper": r2[1]}

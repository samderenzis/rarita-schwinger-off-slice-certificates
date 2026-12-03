"""GEN43 Paper 3 / C26 runner: shared set-up (Claude-written 2026-12-01, under pre-registration v3,
GEN43_P3_C26_PREREGISTRATION_2026-12-01_0734.md).

The certificates repository (rarita-schwinger-off-slice-certificates @ 0dce145) is used READ-ONLY: the verifier
package gen43_trackb.mv (E2's arithmetic and the restricted matrix A) and the SymPy model B6_audit_q_free/bhmap_defs
(E1's model). Nothing in the repository is modified.
"""
import hashlib
import json
import os
import sys
from fractions import Fraction

REPO = None
# S2 (pre-registration v7, section 2.1; deviation log DEVIATIONS_S2.md, item C-1): the installed point (b2, m2) or None.
S2_POINT = None
PAPER_POINT = (Fraction(1, 3), Fraction(823, 142944))

# Pinned inputs (SHA-256 of the shipped certificate files at 0dce145).
PINNED = {
    "G5-B20-crossing-poly-and-disc.json": "0e825f45656fae7d3e9398f9014fc53079db0df5df803c4a3b97040400b8204e",
    "G5-B22-jordan-slice-crossing.json": "534fea383b4e4ffe74ce574d83e18451d5a9f162ada08d9d64e51038323057ab",
    "G5-B36-offslice-crossing-tau=11_100-eps-approx-0.3447.json": "a7aa28ac3d6830fd16e2c5e831d5768c0a0d951ececb2a10652181a821249222",
    "G5-B36-offslice-crossing-tau=1_10-eps-approx-9.9579.json": "706b2744b3f57a30222543c2f345ec075b3f12347c1e614c15860d3f8f7a1f72",
    "G5-B36-offslice-crossing-tau=1_20-eps-approx-1.7454.json": "7d85899e333e7a945535aef84a2d2dd603cae587a04ed7722c41175f172b2315",
    "G5-B36-offslice-crossing-tau=9_100-eps-approx-0.3533.json": "5250a526336105368a3bb1e21ff2ba0f30369eb1633f0196bbb3ab1b8e61f4d3",
}

# The pre-registered grid (v3 section 3). Order is fixed: by w, then tau, as listed.
W_WIT = Fraction(823, 47648)
GRID_W = [Fraction(1, 100), Fraction(169, 10000), W_WIT, Fraction(49, 2500), Fraction(289, 10000)]
GRID_TAU = [Fraction(1, 20), Fraction(1, 10), Fraction(1, 5), Fraction(3, 10), Fraction(1, 2), Fraction(7, 10),
            Fraction(9, 10)]
MIRROR = (W_WIT, Fraction(-1, 5))
M2 = Fraction(823, 142944)          # m^2 of model G-5
NEG_CAP = 10000                     # negative-control search cap (v3 section 3)


def setup(repo):
    global REPO
    REPO = os.path.abspath(repo)
    for p in (REPO, os.path.join(REPO, "B6_audit_q_free")):
        if p not in sys.path:
            sys.path.insert(0, p)
    certdir = cert_dir()
    for name, h in PINNED.items():
        got = sha256_file(os.path.join(certdir, name))
        if got != h:
            raise SystemExit(f"PINNED INPUT MISMATCH {name}: {got}")
    return REPO


def cert_dir():
    return os.path.join(REPO, "gen43_trackb", "stageb", "certificates")


def load_cert(name):
    # S3 (pre-registration v9, 2.3; deviation D-S3-2): pinned B-certificates hold c = -1/3 objects. They may be loaded
    # only when no c is installed or the installed c is -1/3 (planted bug P-M6 checks this refusal).
    from . import model_c as _MC
    if _MC.C_ACTIVE is not None and _MC.C_ACTIVE != Fraction(-1, 3):
        raise RuntimeError(f"S3 REFUSAL: pinned certificate {name} requested at c = {_MC.C_ACTIVE} != -1/3")
    if S2_POINT is not None and tuple(S2_POINT) != PAPER_POINT:
        raise RuntimeError(f"S2 REFUSAL: pinned certificate {name} requested at the non-paper point "
                           f"(b2, m2) = ({S2_POINT[0]}, {S2_POINT[1]})")
    with open(os.path.join(cert_dir(), name), encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sha256_obj(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def fs(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def poly_json(p):
    return [fs(c) for c in p]


def jordan_ranks(blocks, n=12, upto=None):
    """Rank sequence rho_j = n - sum_b min(b, j) for a Jordan type given by block sizes at one eigenvalue."""
    out = [n]
    j = 1
    while True:
        out.append(n - sum(min(b, j) for b in blocks))
        if out[-1] == out[-2]:
            return out
        j += 1


def type_from_ranks(rho):
    """Block sizes from a stabilised rank sequence (C26-L1)."""
    ge = [rho[j - 1] - rho[j] for j in range(1, len(rho))]   # number of blocks of size >= j
    sizes = []
    for j in range(len(ge)):
        exact = ge[j] - (ge[j + 1] if j + 1 < len(ge) else 0)
        sizes += [j + 1] * exact
    return sorted(sizes, reverse=True)


def type_str(sizes):
    if not sizes:
        return "none"
    from collections import Counter
    c = Counter(sizes)
    return "+".join((f"{k}J{s}" if k > 1 else f"J{s}") for s, k in sorted(c.items(), key=lambda t: -t[0]))

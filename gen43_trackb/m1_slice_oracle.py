"""M1: independent slice oracle (§3).  q_slice = lam * sqrt(2/3) * m with lam = +sqrt(lam2).

Written from the declared formula only; imports nothing from frozen code.
Exact result: q^2 = 2 lam2 m^2 / 3, so q = sqrt(rho) * m with rho = 2 lam2 / 3 rational.
It is returned in canonical QSQRT form (q = factor * sqrt(d), d square-free integer > 1)
or as QQ when rho is a rational square.  Stage A: declared synthetic/rational inputs only.
"""
from fractions import Fraction

from . import canon
from .mv import qsqrt as QS


def q_slice(lam2, m):
    lam2, m = Fraction(lam2), Fraction(m)
    if not (0 < lam2 < 1):
        raise ValueError("declared domain: 0 < lam2 < 1")
    if m <= 0:
        raise ValueError("declared domain: m > 0")
    res = QS.normalize(Fraction(2, 3) * lam2)
    if res[0] == "QQ":
        return {"type": "QQ", "value": canon.frac_to_str(res[1] * m)}
    return {"type": "QSQRT", "d": res[1], "factor": canon.frac_to_str(res[2] * m)}


def certificate(lam2, m, claim_id=None):
    """M1 output as a gen43-cert/1 certificate, to be checked independently by M-V."""
    lam2, m = Fraction(lam2), Fraction(m)
    q = q_slice(lam2, m)
    return {
        "schema_version": "gen43-cert/1",
        "claim_id": claim_id or f"M1-q_slice-lam2={canon.frac_to_str(lam2)}-m={canon.frac_to_str(m)}",
        "claim_type": "q_slice",
        "system": "synthetic",
        "variables": {"inputs": ["lam2", "m"], "branch": "lam=+sqrt(lam2)"},
        "coefficient_representation": {"type": "QQ"},
        "objects": {"lam2": canon.frac_to_str(lam2), "m": canon.frac_to_str(m), "q": q, "branch": "lam=+sqrt(lam2)",
                    "formula": "q_slice = lam * sqrt(2/3) * m, lam = +sqrt(lam2)"},
        "depends_on": [],
        "input_hashes": {},
        "generator": "gen43_trackb.m1_slice_oracle 0.1.0",
        "verdict_generator": "CERTIFIED",
    }

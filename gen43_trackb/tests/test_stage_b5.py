"""B5 checks that no genuine claim and no negative control can exercise (broken objects, patched in)."""
import json
import os
import unittest
from unittest import mock

from gen43_trackb.mv import boxcheck as BX, g5_claims as GC, g5_claims_b3 as G3, g5_claims_b5 as G5, verifier as MV
from gen43_trackb.mv.mpoly import MPoly

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(os.path.dirname(HERE), "stageb", "certificates")


def cert_prefix(prefix):
    for fn in sorted(os.listdir(CERTS)):
        with open(os.path.join(CERTS, fn), "rb") as f:
            c = json.loads(f.read().decode("utf-8"))
        if c["claim_id"].startswith(prefix):
            return c
    raise KeyError(prefix)


def verify(c):
    return MV.verify_one(c, dict(c["input_hashes"]))


class BrokenObjectsB5(unittest.TestCase):
    def test_sq_box_needs_R_positive(self):
        """Only the R > 0 proof fails (patched): the certificate must be REFUTED, not CERTIFIED."""
        c = cert_prefix("G5-B38-real-roots-mu=13/100")
        M, _ = GC._model(c)
        qh, _d = G3._checked_qhat(c, M)
        a0, a1, a2 = G3._y_coeffs(qh)
        disc = a1 * a1 - a2 * a0 * 4
        em = MPoly(4, {(0, 1, 1, 0): 1})
        D = disc.exact_div(em * em)
        D0 = MPoly(4, {e: cc for e, cc in D.t.items() if e[3] == 0})
        R = (D - D0).exact_div(MPoly(4, {(0, 0, 0, 2): 1}))
        target = MPoly(3, {e[1:]: cc for e, cc in R.t.items()})
        real = BX.prove_nonneg

        def fake(p, box, strict=False, leaves=None, max_depth=0):
            if p == target:
                return "REFUTED", {"point": [], "value": "patched"}
            return real(p, box, strict=strict, leaves=leaves, max_depth=max_depth)
        with mock.patch.object(BX, "prove_nonneg", fake):
            self.assertEqual(verify(c)["verdict"], "REFUTED")

    def test_sq_box_unproven_is_inconclusive(self):
        """One sign proof returns UNPROVEN (patched): the verdict must be INCONCLUSIVE, never CERTIFIED."""
        c = cert_prefix("G5-B38-real-roots-mu=13/100")
        real = BX.prove_nonneg
        calls = []

        def fake(p, box, strict=False, leaves=None, max_depth=0):
            calls.append(1)
            if len(calls) == 2:
                return "UNPROVEN", {"reason": "patched"}
            return real(p, box, strict=strict, leaves=leaves, max_depth=max_depth)
        with mock.patch.object(BX, "prove_nonneg", fake):
            self.assertEqual(verify(c)["verdict"], "INCONCLUSIVE")

    def test_crossing_needs_simple_root(self):
        """Qhat replaced (patched) by d0 (y - r^2)^2 at the point: r is a crossing but a double root of Qhat, so the
        require_crossing certificate must be REFUTED even though the rank sequence (from the true A) matches."""
        c = cert_prefix("G5-B36-offslice-crossing-tau=11/100")
        from fractions import Fraction
        t0 = Fraction(c["objects"]["point"]["tau"])
        r2 = (1 + t0 * t0) ** 2
        real = G3._y_coeffs

        def fake(qh):
            a0, a1, a2 = real(qh)
            return a2 * r2 * r2, a2 * (-2 * r2), a2
        with mock.patch.object(G5, "_y_coeffs", fake):
            r = verify(c)
        self.assertEqual(r["verdict"], "REFUTED")
        self.assertIn("multiple root", r["reason"])

    def test_claim_id_charset_enforced_in_batch(self):
        """A '~' in a claim id is rejected by the batch structure check (found in B5 integration)."""
        c = cert_prefix("G5-B37-tau0-double-root-mu=13/100")
        c["claim_id"] = c["claim_id"] + "~x"
        out = MV.verify_batch([c], dict(c["input_hashes"]))
        self.assertEqual(out["batch_structure_status"], "FAIL")


if __name__ == "__main__":
    unittest.main()

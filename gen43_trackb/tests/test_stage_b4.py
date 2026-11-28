"""B3 checks that the genuine (true) claims cannot exercise: broken objects must be rejected; exact sign rule."""
import json
import os
import unittest
from fractions import Fraction as Fr
from unittest import mock

from gen43_trackb.mv import g5 as G, g5_claims as GC, g5_claims_b3 as G3, verifier as MV
from gen43_trackb.mv.gpoly import GPoly, mscale
from gen43_trackb.mv.mpoly import MPoly

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(os.path.dirname(HERE), "stageb", "certificates")


def cert(cid):
    with open(os.path.join(CERTS, cid + ".json"), "rb") as f:
        return json.loads(f.read().decode("utf-8"))


def verify(c):
    return MV.verify_one(c, dict(c["input_hashes"]))


class SignRule(unittest.TestCase):
    def test_exact_signs_in_quadratic_field(self):
        cases = [((3, -1, 2), 1), ((1, -1, 2), -1), ((-3, 1, 2), -1), ((-1, 1, 2), 1), ((2, -1, 4), 0),
                 ((0, -5, 3), -1), ((7, 0, 3), 1), ((Fr(-1, 2), Fr(1, 3), Fr(9, 4)), 0), ((1, 1, 2), 1), ((-1, -1, 2), -1)]
        for (a, b, w), want in cases:
            with self.subTest(a=a, b=b, w=w):
                self.assertEqual(G3._sgn_qs(Fr(a), Fr(b), Fr(w)), want)


class BrokenObjectsB3(unittest.TestCase):
    def setUp(self):
        GC._CACHE.clear()

    def tearDown(self):
        GC._CACHE.clear()
        G._MODELS.clear()

    def test_C1_square_rejects_scaled_C1(self):
        c = cert("G5-B19-C1-square")
        orig = G.Model.C1
        G._MODELS.clear()
        with mock.patch.object(G.Model, "C1", lambda self, v: mscale(orig(self, v), 2)):
            self.assertEqual(verify(c)["verdict"], "REFUTED")

    def test_homogeneity_rejects_inhomogeneous_P(self):
        c = cert("G5-B18-homogeneity")
        orig = G.Model.Bnum

        def bad(self, v):
            B = orig(self, v)
            B[0][0] = B[0][0] + GPoly.const(self.n, 1)       # a degree-0 term breaks homogeneity
            return B
        G._MODELS.clear()
        with mock.patch.object(G.Model, "Bnum", bad):
            self.assertEqual(verify(c)["verdict"], "REFUTED")

    def test_endpoint_rejects_chart_disagreement(self):
        c = cert("G5-B17-endpoint-chart2")
        orig = G3._checked_qhat

        def shifted(cc, M):
            qh, d0 = orig(cc, M)
            return qh + MPoly(4, {(0, 0, 0, 0): 1}), d0      # Qhat changed (also at tau = 1)
        with mock.patch.object(G3, "_checked_qhat", shifted):
            self.assertEqual(verify(c)["verdict"], "REFUTED")


if __name__ == "__main__":
    unittest.main()


class BrokenObjectsB4(unittest.TestCase):
    def test_real_roots_box_needs_d0_sign(self):
        """Only the d0-sign proof fails (patched); the certificate must not be CERTIFIED."""
        from gen43_trackb.mv import g5_claims_b4 as G4
        c = cert("G5-B31-real-roots-witness-band")
        M, _ = GC._model(c)
        qh, _d = G3._checked_qhat(c, M)
        a0, a1, a2 = G3._y_coeffs(qh)
        target = MPoly(3, {e[1:]: cc for e, cc in a2.t.items()})
        real = G4.prove_nonneg

        def fake(p, box, strict=False, leaves=None, max_depth=0):
            if p == target:
                return "REFUTED", {"point": [], "value": "patched"}
            return real(p, box, strict=strict, leaves=leaves, max_depth=max_depth)
        with mock.patch.object(G4, "prove_nonneg", fake):
            self.assertEqual(verify(c)["verdict"], "REFUTED")

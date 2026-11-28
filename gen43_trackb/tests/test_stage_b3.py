"""Representation-independence property tests (plan §3 M2-B: corroboration only; never upgrades a verdict).

Conjugate every Gamma by a fixed invertible matrix S over Q(i): Gamma'^a = S Gamma^a S^-1. Clifford
relations, det M, det S0, the chart, the block structure of A, R8, the dispersion identity and the frozen
spectral checks are basis-invariant and must still be CERTIFIED; the entry-level comparison with the frozen
matrix (B11) is representation-specific and must be REFUTED; the claim "S0 is diagonal" is
representation-specific and must be REFUTED.
"""
import json
import os
import unittest
from fractions import Fraction as Fr
from unittest import mock

from gen43_trackb.mv import g5 as G, g5_claims as GC, verifier as MV
from gen43_trackb.mv.gpoly import const_det, const_inverse

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(os.path.dirname(HERE), "stageb", "certificates")
Z = Fr(0)
S_SP = [[(Fr(1), Z), (Fr(1, 2), Fr(1, 3)), (Z, Z), (Fr(2), Z)],
        [(Z, Z), (Fr(1), Z), (Z, Fr(-1)), (Fr(1, 5), Z)],
        [(Z, Z), (Z, Z), (Fr(2), Z), (Fr(1), Fr(1))],
        [(Fr(-1, 3), Z), (Z, Z), (Z, Z), (Fr(1), Fr(-1))]]


def cert(cid):
    with open(os.path.join(CERTS, cid + ".json"), "rb") as f:
        return json.loads(f.read().decode("utf-8"))


def transformed_gamma():
    Si = const_inverse(S_SP)
    return [G._cm(G._cm(S_SP, g), Si) for g in G.GAMMA]


class RepresentationIndependence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.input_bytes = None
        cls.gamma = transformed_gamma()

    def run_with(self, cid, edit=None):
        c = cert(cid)
        if edit:
            edit(c)
        G._MODELS.clear()
        GC._CACHE.clear()
        try:
            with mock.patch.object(G, "GAMMA", self.gamma):
                return MV.verify_one(c, dict(c["input_hashes"]), self.input_bytes)
        finally:
            G._MODELS.clear()
            GC._CACHE.clear()

    def test_S_is_invertible_and_not_unitary_trivial(self):
        self.assertNotEqual(const_det(S_SP), (Z, Z))
        self.assertNotEqual(self.gamma, G.GAMMA)

    def test_clifford_and_detM(self):
        with mock.patch.object(G, "GAMMA", self.gamma):
            self.assertTrue(G.clifford_ok())
            self.assertEqual(const_det(G.MM_const()), (Fr(81), Z))

    def test_invariant_claims_still_certified(self):
        for cid in ("G5-B00-clifford", "G5-B03-reduction-LP-C1L", "G5-B06-kernel-chart",
                    "G5-B07-restricted-PK-KA", "G5-B08-R8-rank-bound", "G5-B09-dispersion",
                    "G5-B10-frozen-consistency"):
            with self.subTest(cid=cid):
                r = self.run_with(cid)
                self.assertEqual(r["verdict"], "CERTIFIED", r["reason"])

    def test_LLdag_is_representation_specific(self):
        # L L^dag = 3|xi|^2 I uses the conjugate transpose; it is invariant under unitary S only.
        # rank L = 4 itself is basis-invariant and is also certified by the chart (L_k^2 = delta_k I4).
        r = self.run_with("G5-B01-LLdag-general")
        self.assertEqual(r["verdict"], "REFUTED", r["reason"])

    def test_detS0_invariant_but_diagonal_form_is_not(self):
        r = self.run_with("G5-B04-detS0-factorization", lambda c: c["objects"].pop("claimed_diagonal_S0"))
        self.assertEqual(r["verdict"], "CERTIFIED", r["reason"])
        r = self.run_with("G5-B04-detS0-factorization")
        self.assertEqual(r["verdict"], "REFUTED", r["reason"])


if __name__ == "__main__":
    unittest.main()

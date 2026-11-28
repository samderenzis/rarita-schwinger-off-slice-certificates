"""Stage B M-V checks that the genuine (true) claims cannot exercise: feed M-V a deliberately broken
object and require that the check rejects it. Synthetic perturbations only; uses the shipped certificates."""
import copy
import json
import os
import unittest
from unittest import mock

from gen43_trackb.mv import boxcheck, g5 as G, g5_claims as GC, verifier as MV
from gen43_trackb.mv.gpoly import GPoly, mscale

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(os.path.dirname(HERE), "stageb", "certificates")


def cert(cid):
    with open(os.path.join(CERTS, cid + ".json"), "rb") as f:
        return json.loads(f.read().decode("utf-8"))


def own_record(c):
    return dict(c["input_hashes"])   # a stand-in M0 record holding exactly this certificate's digests


class BrokenObjects(unittest.TestCase):
    def setUp(self):
        GC._CACHE.clear()

    def tearDown(self):
        GC._CACHE.clear()

    def test_reduction_rejects_wrong_C1(self):
        c = cert("G5-B03-reduction-LP-C1L")
        orig = G.Model.C1
        with mock.patch.object(G.Model, "C1", lambda self, v: mscale(orig(self, v), 2)):
            r = MV.verify_one(c, own_record(c))
        self.assertEqual(r["verdict"], "REFUTED", r["reason"])

    def test_R8_rejects_rank3_block(self):
        c = cert("G5-B08-R8-rank-bound")
        M, _ = GC._model(c)
        R = copy.copy(GC._restricted(M))
        At = [[e.copy() for e in row] for row in R["At"]]
        At[0][0] = At[0][0] + GPoly.const(4, 1)
        R["At"] = At
        with mock.patch.object(GC, "_restricted", lambda M: R):
            r = MV.verify_one(c, own_record(c))
        self.assertEqual(r["verdict"], "REFUTED", r["reason"])

    def test_detS0_box_unproven_sign_is_inconclusive(self):
        c = cert("G5-B05-detS0-nonzero-example-box")
        with mock.patch.object(boxcheck, "prove_nonneg", lambda *a, **k: ("UNKNOWN", {})):
            r = MV.verify_one(c, own_record(c))
        self.assertEqual(r["verdict"], "INCONCLUSIVE", r["reason"])

    def test_dispersion_rejects_wrong_outer_block(self):
        c = cert("G5-B09-dispersion")
        M, _ = GC._model(c)
        R = copy.copy(GC._restricted(M))
        At = [[e.copy() for e in row] for row in R["At"]]
        At[8][8] = At[8][8] + GPoly.const(4, 1)   # changes the trace of the outer block
        R["At"] = At
        with mock.patch.object(GC, "_restricted", lambda M: R):
            r = MV.verify_one(c, own_record(c))
        self.assertEqual(r["verdict"], "REFUTED", r["reason"])


if __name__ == "__main__":
    unittest.main()

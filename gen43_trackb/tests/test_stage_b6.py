"""B6 checks that no genuine claim and no negative control can exercise (broken objects, patched in)."""
import json
import os
import unittest
from unittest import mock

from gen43_trackb.mv import boxcheck as BX, g5_claims as GC, g5_claims_b3 as G3, g5_claims_b6 as G6, verifier as MV
from gen43_trackb.mv.mpoly import MPoly

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(os.path.dirname(HERE), "stageb", "certificates")


def cert_prefix(prefix, meth=None):
    for fn in sorted(os.listdir(CERTS)):
        with open(os.path.join(CERTS, fn), "rb") as f:
            c = json.loads(f.read().decode("utf-8"))
        if c["claim_id"].startswith(prefix) and (meth is None or c["objects"].get("D_method") == meth):
            return c
    raise KeyError(prefix)


def verify(c):
    return MV.verify_one(c, dict(c["input_hashes"]))


def _targets(c):
    M, _ = GC._model(c)
    qh, _d = G3._checked_qhat(c, M)
    a0, a1, a2 = G3._y_coeffs(qh)
    D = (a1 * a1 - a2 * a0 * 4).exact_div(MPoly(4, {(0, 1, 1, 0): 1}) * MPoly(4, {(0, 1, 1, 0): 1}))
    D0 = MPoly(4, {e: cc for e, cc in D.t.items() if e[3] == 0})
    R = (D - D0).exact_div(MPoly(4, {(0, 0, 0, 2): 1}))
    t = G6._three
    return {"D": t(D), "R": t(R), "d0": t(a2), "-a1": t(a1) * (-1)}


class BrokenObjectsB6(unittest.TestCase):
    def _only_fails(self, c, key):
        target = _targets(c)[key]
        real = BX.prove_nonneg

        def fake(p, box, strict=False, leaves=None, max_depth=0):
            if p == target:
                return "REFUTED", {"point": [], "value": "patched"}
            return real(p, box, strict=strict, leaves=leaves, max_depth=max_depth)
        with mock.patch.object(BX, "prove_nonneg", fake):
            return verify(c)["verdict"]

    def test_each_box_subproof_is_required(self):
        """Each sign proof of g5_real_roots_box_a0sq, failing alone (patched), must give REFUTED."""
        for meth, keys in (("plain", ("D", "d0", "-a1")), ("sq", ("R", "d0", "-a1"))):
            c = cert_prefix("G5-B40-real-roots-a0sq-mu=1/10")      # all shipped leaves use "sq"
            if meth == "plain":
                c["objects"]["D_method"] = "plain"
                del c["objects"]["claimed_S"], c["objects"]["claimed_c"]
                self.assertEqual(verify(c)["verdict"], "CERTIFIED")   # the unpatched plain variant is true
            for key in keys:
                with self.subTest(method=meth, check=key):
                    self.assertEqual(self._only_fails(c, key), "REFUTED")

    def test_box_unproven_is_inconclusive(self):
        c = cert_prefix("G5-B40-real-roots-a0sq", "sq")
        real = BX.prove_nonneg

        def fake(p, box, strict=False, leaves=None, max_depth=0):
            return "UNPROVEN", {"reason": "patched"}
        with mock.patch.object(BX, "prove_nonneg", fake):
            self.assertEqual(verify(c)["verdict"], "INCONCLUSIVE")

    def test_zero_speed_needs_simple_y_root(self):
        """a1 replaced by 0 (patched): y = 0 would be a double root of Qhat; must be REFUTED."""
        c = cert_prefix("G5-B41-zero-speed-mu=3/25")
        real = G3._y_coeffs

        def fake(qh):
            a0, a1, a2 = real(qh)
            return a0, a1 * 0, a2
        with mock.patch.object(G6, "_y_coeffs", fake):
            r = verify(c)
        self.assertEqual(r["verdict"], "REFUTED")
        self.assertIn("multiple root", r["reason"])


if __name__ == "__main__":
    unittest.main()

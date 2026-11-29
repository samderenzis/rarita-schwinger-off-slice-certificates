"""B0 synthetic unit tests (package v5 7.3; Amendment 1 T-MINV).  SYNTHETIC: these inputs are unit-test cases,
never registered certificates.  Run: python -m unittest discover -s gen43_trackb_b0/tests -t .
"""
import ast
import os
import unittest
from fractions import Fraction as F

from gen43_trackb.mv import g5 as G
from gen43_trackb.mv import verifier as V
from gen43_trackb.mv.gpoly import const_det, const_inverse, const_mul

from gen43_trackb_b0 import checker as CK
from gen43_trackb_b0 import qitheta as QT
from gen43_trackb_b0 import register as RG

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)


def poly(*c):
    return tuple(F(x) for x in c)


def P_of(p, f, lo, hi, mr=200, o=None):
    return {"p": poly(*p), "f": poly(*f), "lo": F(lo), "hi": F(hi), "mr": mr, "o": o or {}}


class TFactor(unittest.TestCase):
    # p = (t^2 - 2)(t^2 - 3) = t^4 - 5 t^2 + 6;  I = [7/5, 3/2] isolates sqrt(2)
    P_IRR = (6, 0, -5, 0, 1)

    def test_T_IRRED_reducible_candidate_rejected_at_irred(self):
        P = P_of(self.P_IRR, self.P_IRR, "7/5", "3/2")
        T = CK._Trace()
        with self.assertRaises(QT.B0Error) as e:
            CK._factor(P, T)
        self.assertEqual((e.exception.verdict, e.exception.tag), ("REFUTED", "[FACTOR-IRRED]"))
        self.assertEqual(T.stages[:2], [["[FACTOR-DIV]", "PASS"], ["[FACTOR-ROOT]", "PASS"]])

    def test_T_IRRED_true_factor_passes(self):
        P = P_of(self.P_IRR, (-2, 0, 1), "7/5", "3/2")
        CK._factor(P, CK._Trace())

    def test_T_FACTSEL(self):
        # p = (t - 5)(t^2 - 2) = t^3 - 5 t^2 - 2 t + 10, I = [1, 2]
        p = (10, -2, -5, 1)
        with self.assertRaises(QT.B0Error) as e:
            CK._factor(P_of(p, (-5, 1), 1, 2), CK._Trace())
        self.assertEqual((e.exception.verdict, e.exception.tag), ("REFUTED", "[FACTOR-ROOT]"))
        CK._factor(P_of(p, (-2, 0, 1), 1, 2), CK._Trace())

    def test_factor_div(self):
        with self.assertRaises(QT.B0Error) as e:
            CK._factor(P_of((-2, 0, 1), (-F(7, 5), 1), 1, 2), CK._Trace())
        self.assertEqual(e.exception.tag, "[FACTOR-DIV]")

    def test_irreducibility_tests(self):
        self.assertTrue(QT.irreducible_over_q(poly(-2, 0, 1)))
        self.assertFalse(QT.irreducible_over_q(poly(-4, 0, 1)))
        self.assertFalse(QT.irreducible_over_q(poly(*self.P_IRR)))
        self.assertFalse(QT.irreducible_over_q(poly(1, 0, 0, 0, 4)))     # 4t^4 + 1 = (2t^2+2t+1)(2t^2-2t+1)
        self.assertTrue(QT.irreducible_over_q(poly(-2, 0, 0, 0, 1)))     # t^4 - 2


class TModIso(unittest.TestCase):
    def test_T_MODF(self):
        p, f = poly(6, 0, -5, 0, 1), poly(-2, 0, 1)
        x = (poly(-2, 0, 1), ())
        self.assertTrue(QT.zero_mod(x, f))
        self.assertFalse(QT.zero_mod(x, p))

    def test_T_ISO(self):
        p = poly(*TFactor.P_IRR)
        self.assertEqual(QT.count_roots_closed(p, 0, 2), 2)
        self.assertEqual(QT.count_roots_closed(p, F(1, 10), F(1, 2)), 0)
        self.assertEqual(QT.count_roots_closed(p, F(7, 5), F(3, 2)), 1)
        for lo, hi in ((0, 2), (F(1, 10), F(1, 2))):
            with self.assertRaises(QT.B0Error) as e:
                CK._isolation(P_of(TFactor.P_IRR, TFactor.P_IRR, lo, hi), CK._Trace())
            self.assertEqual((e.exception.verdict, e.exception.tag), ("INCONCLUSIVE", "[ISOLATION]"))


class TIntervals(unittest.TestCase):
    def test_T_REFINE(self):
        f = poly(-2, 0, 1)
        a = (poly(-F(7, 5), 1), ())                      # sqrt(2) - 7/5 ~ 0.0142: nonzero, small
        e = QT.ciev(a, QT.Iv(1, 2))
        self.assertTrue(e.re.has_zero())                 # the unrefined enclosure cannot decide
        res, k = QT.certify_nonzero(a, f, QT.Root(f, 1, 2), 200)
        self.assertEqual(res, "NONZERO")
        self.assertGreater(k, 0)
        res, _ = QT.certify_nonzero(a, f, QT.Root(f, 1, 2), 0)
        self.assertEqual(res, "UNDECIDED")

    def test_zero_detected_exactly(self):
        f = poly(-2, 0, 1)
        self.assertEqual(QT.certify_nonzero((poly(-2, 0, 1), ()), f, QT.Root(f, 1, 2), 10)[0], "ZERO")

    def test_det_nonzero(self):
        f = poly(-2, 0, 1)
        one, t = (poly(1), ()), (poly(0, 1), ())
        M = [[t, one], [one, t]]                          # det = t^2 - 1 = 1 at sqrt 2
        self.assertEqual(QT.det_nonzero(M, f, QT.Root(f, 1, 2), 50)[0], "NONZERO")

    def test_T_O5_SYNTHETIC(self):
        """SYNTHETIC stand-in for the pre-registered O5 behaviour (O5 itself is not constructible on the
        registered data, U-4): a d0 enclosure containing 0 with max_refine 0 gives INCONCLUSIVE [NONZERO-d0]."""
        f = poly(-2, 0, 1)
        P = P_of(f, f, 1, 2, o={"nonzero_proofs": {"d0": {"interval": ["1", "2"], "max_refine": 0}}})
        with self.assertRaises(QT.B0Error) as e:
            CK._nonzero_d0(P, (poly(-F(7, 5), 1), ()), CK._Trace())
        self.assertEqual((e.exception.verdict, e.exception.tag), ("INCONCLUSIVE", "[NONZERO-d0]"))


class TStatic(unittest.TestCase):
    """T-STATIC: the proof-bearing modules never invert ring elements (R1).  Constant-matrix inversion of M
    (const_inverse) is allowed; xgcd / ginv / Field / .inv( on elements are not."""
    FORBIDDEN_NAMES = {"xgcd", "ginv", "Field"}

    def test_no_ring_inversion(self):
        for mod in ("checker.py", "qitheta.py"):
            with open(os.path.join(PKG, mod), encoding="utf-8") as fh:
                tree = ast.parse(fh.read())
            for node in ast.walk(tree):
                if isinstance(node, ast.Name):
                    self.assertNotIn(node.id, self.FORBIDDEN_NAMES, f"{mod}: {node.id}")
                if isinstance(node, ast.Attribute):
                    self.assertNotIn(node.attr, self.FORBIDDEN_NAMES | {"inv"}, f"{mod}: .{node.attr}")


class TReg(unittest.TestCase):
    def test_T_REG_runtime_registration(self):
        name = "g5_t_reg_probe"

        def probe(c, rep):
            return "CERTIFIED", "probe", {"probe": True}
        try:
            self.assertEqual(RG.verifier_source_sha256(), RG.VERIFIER_SHA256)
            RG.register({name: probe})
            cert = {"schema_version": "gen43-cert/1", "claim_id": "T-REG-probe", "claim_type": name,
                    "system": "synthetic", "coefficient_representation": {"type": "QQI"}, "objects": {}}
            r = V.verify_one(cert)
            self.assertEqual(r["verdict"], "CERTIFIED")
            self.assertEqual(r["details"], {"probe": True})
        finally:
            V.HANDLERS.pop(name, None)

    def test_b0_names_do_not_collide(self):
        for n in RG.B0_CLAIM_TYPES:
            h = V.HANDLERS.get(n)
            self.assertTrue(h is None or h is CK.HANDLERS_B0[n])


class TMinv(unittest.TestCase):
    """T-MINV (Amendment 1): T0-T7 acceptance assertions, T8-T9 mutation assertions."""

    def setUp(self):
        CK._MCONST.clear()

    tearDown = setUp

    def test_T0_registered_gamma(self):
        for a in range(5):
            self.assertEqual(G.GAMMA[a], CK.REGISTERED_GAMMA[a])

    def test_T1_clifford(self):
        self.assertTrue(G.clifford_ok())

    def test_T2_T3_T4(self):
        M = G.MM_const()
        self.assertEqual(M, CK._paper_M(CK.REGISTERED_GAMMA))
        Mmat = CK._frozen_Mmat(CK.REGISTERED_GAMMA)
        self.assertEqual(M, CK._neg(Mmat))
        self.assertNotEqual(M, Mmat)
        for i in range(4):
            for a in range(4):
                for b in range(4):
                    self.assertEqual(M[4 * i + a][4 * i + b], CK.ZQ)

    def test_T5_T6_T7(self):
        M = G.MM_const()
        self.assertEqual(const_det(M), (F(81), F(0)))
        self.assertEqual(const_det(CK._neg(M)), (F(81), F(0)))
        Minv = const_inverse(M)
        self.assertEqual(const_mul(M, Minv), CK._eye(16))
        self.assertEqual(const_mul(Minv, M), CK._eye(16))
        self.assertTrue(all((81 * x[0]).denominator == 1 and (81 * x[1]).denominator == 1 for r in Minv for x in r))
        self.assertEqual(CK.m_const()[0], M)

    def test_T8_wrong_sign_M_fails(self):
        orig = G.MM_const
        try:
            G.MM_const = lambda: CK._frozen_Mmat(CK.REGISTERED_GAMMA)     # B7-20: Mmat in place of M
            with self.assertRaises(QT.B0Error) as e:
                CK.m_const()
            self.assertEqual(e.exception.tag, "[M-CONST]")
            self.assertTrue(e.exception.reason.startswith(("(a)", "(b)")))
        finally:
            G.MM_const = orig

    def test_T9_other_clifford_representation(self):
        neg = [CK._neg(g) for g in CK.REGISTERED_GAMMA.values()]
        for a in range(5):
            for b in range(5):
                s = [[(x[0] + y[0], x[1] + y[1]) for x, y in zip(r1, r2)]
                     for r1, r2 in zip(const_mul(neg[a], neg[b]), const_mul(neg[b], neg[a]))]
                want = [[(F(2 * G.ETA[a]) if a == b and i == j else F(0), F(0)) for j in range(4)] for i in range(4)]
                self.assertEqual(s, want)                 # passes T1 (Clifford relations)
        self.assertNotEqual(neg[0], CK.REGISTERED_GAMMA[0])   # fails T0
        orig = G.GAMMA
        try:
            G.GAMMA = neg
            with self.assertRaises(QT.B0Error) as e:
                CK.m_const()
            self.assertEqual(e.exception.tag, "[M-CONST]")
            self.assertTrue(e.exception.reason.startswith("(0)"))
        finally:
            G.GAMMA = orig


if __name__ == "__main__":
    unittest.main()

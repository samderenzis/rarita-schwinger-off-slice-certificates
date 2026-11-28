"""B6.6: tests for the items carried forward by the Stage B AI review (record GEN43_STAGE_B_REVIEW_RECORD_2026-11-27_1715).

  C4-1  verify() is dependency-safe: a certificate with depends_on is not reported CERTIFIED by verify() alone;
        verify_one() keeps the single-certificate check; verify_batch() resolves dependencies.
  C4-2  exact (not sampled) monotonicity of the det S^0 zero branches on mu in [1/10, 17/100], and 0 < fraction <= 1
        for every B6 strip.
  P1-1  B14 direction reduction checked numerically at random covectors (spectrum of P(xi) = spectrum of P(rho1,0,rho2,0)).
  P1-12 Jordan structure along the light-cone crossing curve (NUM tool g5_crossing_curve.py).
  P2-4/6/8 defensive checks: dimension of polynomial vs box, strict int d0_sign, square matrix in _power_ranks.
Stdlib only, except P1-1 and P1-12 (SymPy + mpmath; skipped without them or without tools/).
"""
import copy
import glob
import importlib
import json
import os
import random
import sys
import unittest
from fractions import Fraction as F
from itertools import product

from gen43_trackb.mv import boxcheck as BX
from gen43_trackb.mv import verifier as MV
from gen43_trackb.mv.interval import Iv
from gen43_trackb.mv.mpoly import MPoly

try:
    import mpmath as mp
    import sympy as sp
    HAVE_SYMPY = True
except ImportError:   # pragma: no cover
    HAVE_SYMPY = False

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(os.path.dirname(HERE), "stageb", "certificates")
TOOLS = os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools")
HAVE_TOOLS = HAVE_SYMPY and all(os.path.exists(os.path.join(TOOLS, f)) for f in
                                ("g5_crossing_curve.py", "g5_svscaling.py", "g5_crosscheck_16d.py"))


def load_all():
    out = []
    for f in sorted(glob.glob(os.path.join(CERTS, "*.json"))):
        with open(f, "rb") as fh:
            out.append(json.loads(fh.read().decode("utf-8")))
    return out


def closure(cid, by_id):
    """cid and everything it depends on, transitively (dependencies first)."""
    seen, order = set(), []

    def visit(k):
        if k in seen:
            return
        seen.add(k)
        for d in by_id[k].get("depends_on", []):
            visit(d)
        order.append(by_id[k])
    visit(cid)
    return order


def load(prefix):
    for f in sorted(glob.glob(os.path.join(CERTS, "*.json"))):
        with open(f, "rb") as fh:
            c = json.loads(fh.read().decode("utf-8"))
        if c["claim_id"].startswith(prefix):
            return c
    raise KeyError(prefix)


class TestC4_1_DependencySafeVerify(unittest.TestCase):
    def setUp(self):
        allc = load_all()
        self.by_id = {c["claim_id"]: c for c in allc}
        self.b40 = load("G5-B40-real-roots")
        self.chain = closure(self.b40["claim_id"], self.by_id)
        self.nodep = next(c for c in allc if not c.get("depends_on") and c["claim_id"].startswith("G5-"))
        self.rec = {}
        for c in self.chain + [self.nodep]:
            self.rec.update(dict(c["input_hashes"]))

    def test_verify_one_is_the_single_certificate_check(self):
        self.assertEqual(self.b40["depends_on"], ["G5-B09-dispersion"])
        self.assertEqual(MV.verify_one(self.b40, self.rec)["verdict"], "CERTIFIED")

    def test_verify_does_not_certify_with_unchecked_dependencies(self):
        r = MV.verify(self.b40, self.rec)
        self.assertEqual(r["verdict"], "INCONCLUSIVE")
        self.assertIn("dependencies not checked", r["reason"])
        self.assertEqual(r["details"]["own_checks_verdict"], "CERTIFIED")

    def test_verify_without_dependencies_unchanged(self):
        c = self.nodep
        self.assertEqual(MV.verify(c, self.rec), MV.verify_one(c, self.rec))
        self.assertEqual(MV.verify(c, self.rec)["verdict"], "CERTIFIED")

    def test_verify_does_not_change_non_certified_verdicts(self):
        bad = copy.deepcopy(self.b40)
        bad["objects"]["claimed_c0"] = "-1"
        self.assertEqual(MV.verify(bad, self.rec)["verdict"], MV.verify_one(bad, self.rec)["verdict"])

    def test_batch_resolves_dependencies(self):
        b = MV.verify_batch(self.chain, self.rec)
        self.assertGreaterEqual(len(self.chain), 3)                      # B40 -> B09 -> B07 -> ...
        self.assertEqual({r["verdict"] for r in b["results"]}, {"CERTIFIED"})
        lone = MV.verify_batch([self.b40], self.rec)
        self.assertEqual(lone["results"][0]["verdict"], "INCONCLUSIVE")


class TestC4_2_ExactMonotonicity(unittest.TestCase):
    B1, B2, M2 = F(1), F(1, 3), F(823, 142944)

    def branches(self):
        """Each det S^0 zero branch is eps_k(mu) = alpha_k mu + beta_k / mu (exact); returns [(alpha, beta)]."""
        b1, b2, m2 = self.B1, self.B2, self.M2
        out = []
        for s0, s12 in product((1, -1), repeat=2):
            coef = -(s12 * b2 + s0 * s12 * b1) / 3
            # factor = s + s0 g + coef theta, theta = eps mu; s = -b1 b2 mu^2/(6 m2), g = (b1^2+b2^2)(mu^2/m2-12)/24 - 4 m2/3
            a2 = -b1 * b2 / (6 * m2) + s0 * (b1 ** 2 + b2 ** 2) / (24 * m2)        # mu^2 coefficient of s + s0 g
            a0 = s0 * (-(b1 ** 2 + b2 ** 2) / 2 - F(4, 3) * m2)                     # constant term
            out.append((-a2 / coef, -a0 / coef))                                     # eps = -(a2 mu^2 + a0)/(coef mu)
        return out

    def test_branches_match_auditor_closed_forms(self):
        absb = sorted({(abs(a), abs(b)) if a * b >= 0 else (a, b) for a, b in self.branches()})
        mags = {(abs(a), abs(b)) for a, b in self.branches()}
        self.assertEqual(mags, {(F(2978, 823), F(60383, 47648)), (F(65516, 823), F(60383, 23824))})
        self.assertTrue(absb)

    def test_both_zero_magnitudes_strictly_decrease_on_band(self):
        lo, hi = F(1, 10), F(17, 100)
        for a, b in self.branches():
            sgn = 1 if a * lo + b / lo > 0 else -1          # sign of eps_k on the band (constant: checked below)
            for mu in (lo, hi):
                self.assertEqual(1 if a * mu + b / mu > 0 else -1, sgn)
            # d/dmu |eps_k| = sgn (a - b/mu^2), monotone in mu, so its sign on [lo, hi] is fixed by the endpoints
            d_lo, d_hi = sgn * (a - b / lo ** 2), sgn * (a - b / hi ** 2)
            self.assertLess(d_lo, 0)
            self.assertLess(d_hi, 0)

    def test_plan_fractions_in_range(self):
        with open(os.path.join(os.path.dirname(HERE), "stageb", "data", "b6_tiling_plan.json"), "rb") as f:
            plan = json.loads(f.read().decode("utf-8"))
        for st in plan:
            fr = F(st["fraction"])
            self.assertTrue(0 < fr <= 1, st["mu"])
            self.assertTrue(F(st["E"]) > 0, st["mu"])


class TestP2_DefensiveChecks(unittest.TestCase):
    def test_prove_nonneg_rejects_dimension_mismatch(self):
        p = MPoly(2, {(1, 0): F(1), (0, 0): F(1)})
        with self.assertRaises(ValueError):
            BX.prove_nonneg(p, [Iv(F(0), F(1))])
        with self.assertRaises(ValueError):
            BX.prove_nonneg(p, [Iv(F(0), F(1))] * 3)
        self.assertEqual(BX.prove_nonneg(p, [Iv(F(0), F(1))] * 2)[0], "PROVEN")

    def test_d0_sign_must_be_int_one(self):
        c = load("G5-B40-real-roots")
        rec = dict(c["input_hashes"])
        for bad in (True, 1.0, "1", 2, None):
            cc = copy.deepcopy(c)
            cc["objects"]["d0_sign"] = bad
            v = MV.verify_one(cc, rec)["verdict"]
            self.assertIn(v, ("ERROR",), (bad, v))

    def test_power_ranks_needs_square_n_matrix(self):
        from gen43_trackb.mv.aeval import AEval
        from gen43_trackb.mv.g5_claims import G5Error
        from gen43_trackb.mv.g5_claims_b5 import _CM
        from gen43_trackb.mv.g5_claims_b6 import _power_ranks
        cm = _CM(AEval([-2, 0, 1], 1, 2))
        z, one = ((), ()), ((F(1),), ())
        with self.assertRaises(G5Error):
            _power_ranks(cm, [[z, one], [z, z]], 3)
        self.assertEqual(_power_ranks(cm, [[z, one], [z, z]], 2), [2, 1, 0, 0])


@unittest.skipUnless(HAVE_SYMPY, "SymPy/mpmath not installed")
class TestP1_1_RandomDirections(unittest.TestCase):
    def test_spectrum_depends_only_on_plane_norms(self):
        from gen43_trackb.stageb import g5_model as GM
        R = sp.Rational
        g = GM.G5(m_=R(1, 7), lt_=R(2, 5), eps_=R(1, 3), b1_=1, b2_=R(1, 3), pip_=R(1, 2))
        rng = random.Random(1102)
        with mp.workdps(40):
            def spec(xi):
                A = mp.matrix([[mp.mpmathify(sp.N(e, 45)) for e in row] for row in g.P(xi).tolist()])
                return sorted(mp.eig(A, left=False, right=False), key=lambda z: (float(mp.re(z)), float(mp.im(z))))
            for _ in range(4):
                xi = [R(rng.randint(1, 9), rng.randint(1, 5)) * rng.choice((1, -1)) for _ in range(4)]
                r1, r2 = sp.sqrt(xi[0] ** 2 + xi[1] ** 2), sp.sqrt(xi[2] ** 2 + xi[3] ** 2)
                a, b = spec(xi), spec([r1, 0, r2, 0])
                self.assertLess(max(abs(u - v) for u, v in zip(a, b)), mp.mpf(10) ** -25)
                self.assertTrue(all(abs(mp.im(z)) < mp.mpf(10) ** -25 for z in a))


@unittest.skipUnless(HAVE_TOOLS, "SymPy/mpmath or tools/ not available")
class TestP1_12_CrossingCurve(unittest.TestCase):
    def test_jordan_structure_persists_along_curve(self):
        if TOOLS not in sys.path:
            sys.path.insert(0, TOOLS)
        cc = importlib.import_module("g5_crossing_curve")
        rows = cc.run(["1/20", "1/10", "3/10"], 30.0)
        off = [r for r in rows if abs(float(r["eps"])) > 1e-6]
        on = [r for r in rows if abs(float(r["eps"])) <= 1e-6]
        self.assertEqual(len(off), 10)
        self.assertTrue(all(r["pattern"] == [2, 1, 1, 1] for r in off))
        # tau = 1/10 at eps = 0: the Pauli slice itself (the paper's witness direction): two 2x2 blocks
        self.assertTrue(on and all(r["tau"] == "1/10" and r["pattern"] == [2, 2, 1, 1] for r in on))


if __name__ == "__main__":
    unittest.main()

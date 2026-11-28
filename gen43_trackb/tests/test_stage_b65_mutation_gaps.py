"""B6.5: tests aimed at the survivors of the owner's full mutation scan (556 mutants, 2026-11-27, 468 killed).

Each test names the scan mutant(s) it targets. Survivors judged equivalent (no observable behaviour change) are
listed in the B6.5 addendum with the reason; they get no test. These tests check the verifier's arithmetic machinery,
not the physics. Stdlib only, fixed inputs, fast.
"""
import unittest
from fractions import Fraction as F

from gen43_trackb.mv import aeval as AE
from gen43_trackb.mv import boxcheck as BX
from gen43_trackb.mv import linalg as LA
from gen43_trackb.mv import numth as NT
from gen43_trackb.mv import poly as P
from gen43_trackb.mv import qsqrt as QS
from gen43_trackb.mv.interval import Iv
from gen43_trackb.mv.mpoly import MPoly, bernstein_coeffs


def mp(n, d):
    return MPoly(n, {tuple(e): F(c) for e, c in d.items()})


X = mp(1, {(1,): 1})
UNIT = [Iv(F(0), F(1))]


class TestInterval(unittest.TestCase):
    def test_rsub(self):                                   # interval-007
        r = 3 - Iv(F(1), F(2))
        self.assertEqual((r.lo, r.hi), (1, 2))

    def test_pow_rejects_negative_and_non_integer(self):  # interval-014
        with self.assertRaises(ValueError):
            Iv(F(1), F(2)) ** -1
        with self.assertRaises(ValueError):
            Iv(F(1), F(2)) ** 1.5

    def test_even_power_of_positive_interval_is_tight(self):   # interval-024
        r = Iv(F(1, 2), F(1)) ** 2
        self.assertEqual((r.lo, r.hi), (F(1, 4), 1))

    def test_sign_is_zero_when_touching_zero(self):        # interval-044, -047
        self.assertEqual(Iv(F(0), F(1)).sign(), 0)
        self.assertEqual(Iv(F(-1), F(0)).sign(), 0)

    def test_sign_of_small_one_signed_intervals(self):     # interval-048, -049
        self.assertEqual(Iv(F(1, 2), F(1)).sign(), 1)
        self.assertEqual(Iv(F(-1, 2), F(1, 2)).sign(), 0)
        self.assertEqual(Iv(F(-1), F(-1, 2)).sign(), -1)
        self.assertEqual(Iv(F(-1), F(1, 2)).sign(), 0)


class TestBoxcheck(unittest.TestCase):
    P1 = mp(1, {(0,): 1, (1,): -2, (2,): 2})    # 1 - 2x + 2x^2 > 0; Bernstein (1, 0, 1) on [0,1]

    def test_depth_budget_is_exact(self):                  # boxcheck-008, -009 (and -019..-022 via termination)
        self.assertEqual(BX.prove_nonneg(self.P1, UNIT, strict=True, max_depth=0)[0], "UNPROVEN")
        self.assertEqual(BX.prove_nonneg(self.P1, UNIT, strict=True, max_depth=1)[0], "PROVEN")
        leaves = [[Iv(F(0), F(1, 2))], [Iv(F(1, 2), F(1))]]
        self.assertEqual(BX.prove_nonneg(self.P1, UNIT, strict=True, leaves=leaves, max_depth=0)[0], "PROVEN")

    def test_leaf_count_reported(self):                    # boxcheck-010, -017
        st, info = BX.prove_nonneg(self.P1, UNIT, strict=True, max_depth=1)
        self.assertEqual((st, info["leaves_proven"]), ("PROVEN", 2))
        st, info = BX.prove_nonneg(X + 1, UNIT, strict=True)
        self.assertEqual((st, info["leaves_proven"]), ("PROVEN", 1))

    def test_strict_needs_positive_minimum(self):          # boxcheck-013
        self.assertEqual(BX.prove_nonneg(self.P1, UNIT, strict=True, max_depth=0)[0], "UNPROVEN")
        self.assertEqual(BX.prove_nonneg(self.P1, UNIT, strict=False, max_depth=0)[0], "PROVEN")

    def test_unprovable_true_claim_terminates(self):       # boxcheck-019..-022 (depth must grow)
        q = mp(1, {(0,): F(1, 9), (1,): F(-2, 3), (2,): 1})   # (x - 1/3)^2: true >= 0, never Bernstein-provable
        st, info = BX.prove_nonneg(q, UNIT, max_depth=4)
        self.assertEqual(st, "UNPROVEN")
        self.assertIn("max depth", info["reason"])
        self.assertEqual(info["box"], [["5/16", "3/8"]])   # boxcheck-020, -022: depth budget is exactly 4 halvings

    def test_declared_leaves_start_at_depth_zero(self):    # boxcheck-008
        p = mp(1, {(0,): F(3, 4), (1,): -2, (2,): 2})      # P1 - 1/4: Bernstein (3/4, -1/4, 3/4), one split needed
        self.assertEqual(BX.prove_nonneg(p, UNIT, leaves=[UNIT], max_depth=1)[0], "PROVEN")
        self.assertEqual(BX.prove_nonneg(p, UNIT, leaves=[UNIT], max_depth=0)[0], "UNPROVEN")

    def test_contain_poly_default_depth_zero(self):        # boxcheck-043
        st, _ = BX.contain_poly_box(self.P1, UNIT, F(1, 4), F(10))     # P1 - 1/4 has Bernstein (3/4, -1/4, 3/4)
        self.assertEqual(st, BX.NOT_PROVEN)
        st, _ = BX.contain_poly_box(self.P1, UNIT, F(1, 4), F(10), max_depth=1)
        self.assertEqual(st, BX.CONTAINED)

    def test_contain_poly_details_are_dicts(self):         # boxcheck-056, -057
        st, det = BX.contain_poly_box(self.P1, UNIT, F(1, 4), F(10))
        self.assertEqual(st, BX.NOT_PROVEN)
        self.assertIsInstance(det["lower"], dict)
        self.assertIsInstance(det["upper"], dict)

    def test_contain_rational_default_depth_zero(self):    # boxcheck-058
        st, _ = BX.contain_rational_box(self.P1, X + 1, UNIT, F(1, 4), F(10), 1, F(1, 2))
        self.assertEqual(st, BX.NOT_PROVEN)
        st, _ = BX.contain_rational_box(self.P1, X + 1, UNIT, F(1, 4), F(10), 1, F(1, 2), max_depth=1)
        self.assertEqual(st, BX.CONTAINED)

    def test_denominator_margin_is_enforced(self):         # boxcheck-065, -070
        box = [Iv(F(1, 1000), F(1))]
        st, det = BX.contain_rational_box(X, X, box, F(0), F(2), 1, F(1, 10))   # D = x dips below delta
        self.assertEqual(st, BX.FAILED)
        self.assertIsInstance(det["denominator"], dict)

    def test_upper_bound_uses_hi_times_D(self):            # boxcheck-073
        # N/D = 3x/(x+1) on [0,1] lies in [0, 3/2]; claim upper bound 1 is false (value 3/2 at x = 1)
        N, D = mp(1, {(1,): 3}), X + 1
        self.assertEqual(BX.contain_rational_box(N, D, UNIT, F(0), F(1), 1, F(1, 2))[0], BX.FAILED)
        self.assertEqual(BX.contain_rational_box(N, D, UNIT, F(0), F(3, 2), 1, F(1, 2), max_depth=3)[0],
                         BX.CONTAINED)

    def test_refuted_side_gives_failed_with_details(self):  # boxcheck-075..-078
        N, D = mp(1, {(1,): 3}), X + 1
        st, det = BX.contain_rational_box(N, D, UNIT, F(1), F(2), 1, F(1, 2))   # lower bound 1 false at x = 0
        self.assertEqual(st, BX.FAILED)
        self.assertIsInstance(det["lower"], dict)
        self.assertIsInstance(det["upper"], dict)

    def test_not_proven_details(self):                     # boxcheck-083, -084
        q = mp(1, {(0,): F(1, 9), (1,): F(-2, 3), (2,): 1})
        st, det = BX.contain_rational_box(q, X + 1, UNIT, F(0), F(10), 1, F(1, 2))
        self.assertEqual(st, BX.NOT_PROVEN)
        self.assertIsInstance(det["lower"], dict)
        self.assertIsInstance(det["upper"], dict)


class TestPoly(unittest.TestCase):
    def test_powmod(self):                                 # poly-056, -057 (powmod is currently unused)
        m = P.norm([-2, 0, 1])                             # x^2 - 2
        self.assertEqual(P.powmod(P.norm([0, 1]), 5, m), P.norm([0, 4]))       # x^5 = 4x mod x^2 - 2
        self.assertEqual(P.powmod(P.norm([1, 1]), 3, m), P.norm([7, 5]))       # (1+x)^3 = 7 + 5x

    def test_sturm_of_constant(self):                      # poly-066
        self.assertEqual(P.sturm_seq(P.norm([3])), [P.norm([3]), P.ZERO])

    def test_count_roots_argument_checks(self):            # poly-078, -080
        p = P.norm([-2, 0, 1])
        with self.assertRaises(ValueError):
            P.count_roots_open(p, 1, 1)
        with self.assertRaises(ValueError):
            P.count_roots_open(P.norm([-1, 0, 1]), 1, 3)   # only the left endpoint is a root
        with self.assertRaises(ValueError):
            P.count_roots_open(P.norm([-1, 0, 1]), 0, 1)   # only the right endpoint is a root

    def test_primitive_int(self):                          # poly-090, -092
        self.assertEqual(P.primitive_int(P.norm([2, 4])), P.norm([1, 2]))
        self.assertEqual(P.primitive_int(P.norm([F(1, 2), F(-3, 4)])), P.norm([-2, 3]))
        self.assertEqual(P.primitive_int(P.norm([1, -1])), P.norm([-1, 1]))


class TestAEval(unittest.TestCase):
    def ae(self):
        return AE.AEval([-2, 0, 1], 1, 2)                  # theta = sqrt 2, start width 1

    def test_empty_interval_is_aeval_error(self):          # aeval-003 (handlers catch AEvalError, not ValueError)
        with self.assertRaises(AE.AEvalError):
            AE.AEval([-2, 0, 1], 1, 1)
        with self.assertRaises(AE.AEvalError):
            AE.AEval([-2, 0, 1], 2, 1)

    def test_refine_reaches_exact_width_without_extra_step(self):   # aeval-035
        a = self.ae()
        a.refine(F(1, 8))
        self.assertEqual(a.hi - a.lo, F(1, 8))

    def test_refine_limit_is_exact(self):                  # aeval-033, -037, -038
        a = self.ae()
        a.MAX_BISECT = 3
        a.refine(F(1, 8))                                  # needs exactly 3 bisections: allowed
        b = self.ae()
        b.MAX_BISECT = 3
        with self.assertRaises(AE.AEvalError):
            b.refine(F(1, 16))                             # needs 4

    def test_sign_limit_is_exact(self):                    # aeval-041, -049
        # sign(theta - 1.4142) needs a fixed, deterministic number of bisections; find it, then pin the limit
        f = P.norm([F(-14142, 10000), 1])
        a = self.ae()
        self.assertEqual(a.sign(f), 1)
        need, w = 0, F(1)                                  # bisections used = log2(start width / final width)
        while w > a.hi - a.lo:
            w /= 2
            need += 1
        self.assertGreater(need, 3)
        ok = self.ae()
        ok.MAX_BISECT = need
        self.assertEqual(ok.sign(f), 1)
        bad = self.ae()
        bad.MAX_BISECT = need - 1
        with self.assertRaises(AE.AEvalError):
            bad.sign(f)

    def test_enclose_default_width(self):                  # aeval-039
        a = self.ae()
        iv = a.enclose(P.norm([0, 1]))
        self.assertLessEqual(iv.hi - iv.lo, F(1, 2 ** 64))
        self.assertTrue(iv.lo < iv.hi)


class TestMpolyLinalg(unittest.TestCase):
    def test_bernstein_degree_zero_variable(self):         # mpoly-064
        p = mp(2, {(1, 0): 1, (0, 0): 2})                  # depends on x only
        cb, degs = bernstein_coeffs(p, [Iv(F(0), F(1)), Iv(F(0), F(1))])
        self.assertEqual(degs, [1, 0])
        self.assertEqual(sorted(cb.values()), [2, 3])

    def _detq(self, M):
        return LA.det_q(M)

    def test_bareiss_pivot_search_starts_below(self):      # linalg-037
        M = [[1, 2, 0], [0, 0, 1], [0, 3, 4]]              # A[1][1] = 0, row 0 has a nonzero in column 1
        mm = [[MPoly.const(1, x) for x in row] for row in M]
        self.assertEqual(LA.det_bareiss(mm).ev([0]), self._detq(M))
        self.assertEqual(self._detq(M), -3)

    def test_bareiss_singular_column(self):                # linalg-040
        M = [[1, 0, 2], [3, 0, 4], [5, 0, 6]]
        mm = [[MPoly.const(1, x) for x in row] for row in M]
        self.assertEqual(LA.det_bareiss(mm).ev([0]), 0)

    def test_inverse_norm_bound_takes_worst_row(self):     # linalg-060
        B = [[MPoly.const(1, 2), MPoly.const(1, 0)], [MPoly.const(1, 0), MPoly.const(1, 1)]]
        R = [[F(1, 2), 0], [0, F(1, 2)]]                   # I - R B = diag(0, 1/2)
        self.assertEqual(LA.inverse_norm_bound(R, B, [Iv(F(0), F(1))]), F(1, 2))


class TestQsqrtNumth(unittest.TestCase):
    def test_sign_when_square_gap_is_small(self):          # qsqrt-041
        self.assertEqual(QS.sign(1, F(-1, 2), 2), 1)        # 1 - sqrt2/2 > 0, t = 1/2
        self.assertEqual(QS.sign(1, F(-3, 4), 2), -1)       # 1 - 3 sqrt2/4 < 0, t = -1/8
        self.assertEqual(QS.sign(-1, F(1, 2), 2), -1)
        self.assertEqual(QS.sign(F(-1, 2), F(1, 2), 2), 1)

    def test_square_decomposition_rejects_zero(self):      # numth-000
        with self.assertRaises(ValueError):
            NT.square_decomposition(0)
        with self.assertRaises(ValueError):
            NT.square_decomposition(-4)

    def test_square_decomposition_large_prime(self):       # numth-005 (trial division must stop at sqrt)
        self.assertEqual(NT.square_decomposition(100000007), (1, 100000007))
        self.assertEqual(NT.square_decomposition(4 * 100000007), (2, 100000007))

    def test_miller_rabin_guard_at_bound(self):            # numth-026: the bound itself is a composite that
        n = 3317044064679887385961981                      # passes all 13 bases; it must be INCONCLUSIVE
        with self.assertRaises(NT.Inconclusive):
            NT.is_prime(n)
        self.assertEqual([p for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41) if n % p == 0], [])

    def test_divisors_at_limit(self):                      # numth-046
        n = NT.TRIAL_LIMIT ** 2
        with self.assertRaises(NT.Inconclusive):
            NT.divisors(n + 1)
        d = NT.divisors(n)
        self.assertEqual((d[0], d[-1], len(d)), (1, n, 225))


if __name__ == "__main__":
    unittest.main()

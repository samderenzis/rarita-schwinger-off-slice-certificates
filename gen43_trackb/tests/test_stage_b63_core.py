"""B6.3: tests aimed at blind spots found by line coverage and by the automated mutation scan (tools/mutation_scan.py).

Groups:
  * exact-arithmetic corners: interval equality and powers of signed intervals, the rational-theta path of AEVAL,
    containment FAILED / NOT PROVEN branches, number-theory helpers against brute force;
  * M0 provenance failure paths (missing / unreadable / swapped / deleted-mid-read files, empty anchor file,
    paths on different drives);
  * metamorphic tests on the real G-5 certificates: sub-boxes of certified boxes must certify; key order and
    whitespace must not change the canonical hash or the verdict;
  * independent re-check of the B40 conclusion ("all characteristic roots real") at exact rational points inside the
    certified boxes, using only exact evaluation of the certified Qhat (no Bernstein);
  * exhaustive field fuzzing: every object field of one certificate per claim type, replaced by None / "x" / [].

These tests check the verifier's machinery, not the physics. Fixed seeds; stdlib only.
"""
import copy
import json
import os
import random
import shutil
import sys
import tempfile
import unittest
from fractions import Fraction as F
from unittest import mock

from gen43_trackb import canon
from gen43_trackb import m0_provenance as M0
from gen43_trackb.mv import aeval as AE
from gen43_trackb.mv import boxcheck as BX
from gen43_trackb.mv import linalg as LA
from gen43_trackb.mv import qsqrt as QS
from gen43_trackb.mv import numth as NT
from gen43_trackb.mv import poly as P
from gen43_trackb.mv import verifier as MV
from gen43_trackb.mv.interval import Iv, hull, mat_mat, mat_vec, upoly_eval
from gen43_trackb.mv.mpoly import MPoly

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(os.path.dirname(HERE), "stageb", "certificates")


def load(prefix):
    for fn in sorted(os.listdir(CERTS)):
        with open(os.path.join(CERTS, fn), "rb") as f:
            c = json.loads(f.read().decode("utf-8"))
        if c["claim_id"].startswith(prefix):
            return c
    raise KeyError(prefix)


def load_all(prefix):
    out = []
    for fn in sorted(os.listdir(CERTS)):
        with open(os.path.join(CERTS, fn), "rb") as f:
            c = json.loads(f.read().decode("utf-8"))
        if c["claim_id"].startswith(prefix):
            out.append(c)
    return out


# ----------------------------------------------------------------------------------------------- arithmetic corners
class IntervalCorners(unittest.TestCase):
    def test_equality_is_exact(self):
        """Mutation-scan survivor interval-001 (`and` -> `or` in __eq__): equality must compare both ends and type."""
        self.assertEqual(Iv(0, 1), Iv(0, 1))
        self.assertNotEqual(Iv(0, 1), Iv(0, 2))
        self.assertNotEqual(Iv(0, 1), Iv(1, 1))
        self.assertNotEqual(Iv(0, 1), (0, 1))
        self.assertEqual(len({Iv(0, 1), Iv(0, 1), Iv(0, 2)}), 2)

    def test_empty_interval_rejected(self):
        with self.assertRaises(ValueError):
            Iv(1, 0)

    def test_powers_of_signed_intervals(self):
        cases = [((-2, 3), 2, (0, 9)), ((-2, 3), 3, (-8, 27)), ((-3, -1), 2, (1, 9)), ((-3, -1), 3, (-27, -1)),
                 ((1, 2), 0, (1, 1)), ((-1, 1), 4, (0, 1)), ((2, 2), 3, (8, 8))]
        for (a, b), n, (lo, hi) in cases:
            self.assertEqual(Iv(a, b) ** n, Iv(lo, hi), (a, b, n))

    def test_predicates(self):
        self.assertTrue(Iv(0, 1).contains(0) and Iv(0, 1).contains(1) and not Iv(0, 1).contains(F(-1, 10 ** 9)))
        self.assertTrue(Iv(F(1, 4), F(1, 2)).subset(Iv(0, 1)) and not Iv(0, 1).subset(Iv(0, F(1, 2))))
        self.assertTrue(Iv(F(1, 4), F(1, 2)).subset_interior(Iv(0, 1)) and not Iv(0, F(1, 2)).subset_interior(Iv(0, 1)))
        self.assertTrue(Iv(1, 2).excludes_zero() and Iv(-2, -1).excludes_zero() and not Iv(-1, 1).excludes_zero()
                        and not Iv(0, 1).excludes_zero())
        self.assertEqual((Iv(1, 2).sign(), Iv(-2, -1).sign()), (1, -1))
        self.assertEqual((Iv(0, 4).mid(), Iv(0, 4).width(), Iv(-3, 2).mag()), (2, 4, 3))
        self.assertEqual(hull(Iv(0, 1), Iv(3, 4)), Iv(0, 4))

    def test_upoly_eval_encloses(self):
        rng = random.Random(901)
        for _ in range(200):
            p = P.norm([F(rng.randint(-9, 9), rng.randint(1, 3)) for _ in range(rng.randint(1, 6))])
            a = F(rng.randint(-8, 8), 4)
            iv = Iv(a, a + F(rng.randint(1, 8), 4))
            enc = upoly_eval(p, iv)
            for k in range(5):
                x = iv.lo + (iv.hi - iv.lo) * F(k, 4)
                self.assertTrue(enc.contains(P.ev(p, x)))


class AEvalRationalTheta(unittest.TestCase):
    """The defining polynomial may have a RATIONAL root theta (reducible input). Bisection can then land on theta
    exactly; every operation must switch to exact rational arithmetic (lines never run by any certificate)."""

    def setUp(self):
        self.p = P.mul((F(-1, 2), F(1)), (F(-3), F(0), F(1)))      # (x - 1/2)(x^2 - 3); theta = 1/2 in (0, 1)
        self.ae = AE.AEval(self.p, 0, 1)
        self.ae.refine(F(1, 2 ** 40))                                # bisection hits 1/2 exactly

    def test_detects_rational_theta(self):
        self.assertEqual(self.ae.rational, F(1, 2))
        self.assertEqual(self.ae.interval(), Iv(F(1, 2)))

    def test_exact_operations_at_rational_theta(self):
        ae = self.ae
        self.assertTrue(ae.is_zero((F(-1, 2), F(1))))                 # theta - 1/2 = 0
        self.assertFalse(ae.is_zero((F(-3), F(0), F(1))))             # theta^2 - 3 != 0 at 1/2
        self.assertEqual(ae.sign((F(-1, 3), F(1))), 1)
        self.assertEqual(ae.sign((F(-2, 3), F(1))), -1)
        f = (F(2), F(5))                                              # 2 + 5 theta = 9/2
        self.assertEqual(ae.inverse(f), (F(2, 9),))
        self.assertEqual(ae.mul(f, f), (F(81, 4),))
        enc = ae.enclose(f)
        self.assertEqual((enc.lo, enc.hi), (F(9, 2), F(9, 2)))

    def test_inverse_of_zero_raises(self):
        with self.assertRaises((AE.AEvalError, ZeroDivisionError)):
            self.ae.inverse((F(-1, 2), F(1)))

    def test_linear_defining_polynomial(self):
        ae = AE.AEval((F(-1), F(2)), 0, 1)                          # 2x - 1, theta = 1/2
        self.assertTrue(ae.is_zero((F(-1), F(2))))
        self.assertEqual(ae.sign((F(0), F(1))), 1)

    def test_degree_zero_rejected(self):
        with self.assertRaises(AE.AEvalError):
            AE.AEval((F(3),), 0, 1)
        with self.assertRaises(AE.AEvalError):
            AE.AEval((F(-1), F(0), F(1)), 1, 0)                     # a < b required


class ContainmentBranches(unittest.TestCase):
    def test_poly_containment_verdicts(self):
        x = MPoly.var(1, 0)
        p = x * x                                                   # range [0, 1] on [-1, 1]
        box = [Iv(-1, 1)]
        self.assertEqual(BX.contain_poly_box(p, box, F(-1, 10), F(11, 10), max_depth=6)[0], BX.CONTAINED)
        self.assertEqual(BX.contain_poly_box(p, box, F(1, 10), 2, max_depth=6)[0], BX.FAILED)      # value 0 below lo
        self.assertEqual(BX.contain_poly_box(p, box, -1, F(9, 10), max_depth=6)[0], BX.FAILED)     # value 1 above hi

    def test_rational_containment_needs_declared_sign(self):
        one, x = MPoly.const(1, 1), MPoly.var(1, 0)
        st, info = BX.contain_rational_box(one, x + MPoly.const(1, 2), [Iv(0, 1)], 0, 1, None, F(1, 10))
        self.assertEqual(st, BX.NOT_PROVEN)

    def test_tiling_rejections(self):
        rect = [Iv(0, 1), Iv(0, 1)]
        self.assertFalse(BX.check_tiling([Iv(0, 0), Iv(0, 1)], [rect])[0])                 # degenerate rectangle
        self.assertFalse(BX.check_tiling(rect, [[Iv(0, 1)]])[0])                            # wrong dimension
        self.assertFalse(BX.check_tiling(rect, [[Iv(0, 0), Iv(0, 1)], rect])[0])           # degenerate leaf
        self.assertTrue(BX.check_tiling(rect, [rect])[0])


class NumberTheoryBruteForce(unittest.TestCase):
    def test_is_prime_and_divisors(self):
        def brute_prime(n):
            return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))
        for n in range(0, 3000):
            self.assertEqual(NT.is_prime(n), brute_prime(n), n)
        for n in range(1, 600):
            self.assertEqual(sorted(NT.divisors(n)), [d for d in range(1, n + 1) if n % d == 0], n)

    def test_rational_squares(self):
        for num in range(0, 60):
            for den in range(1, 30):
                x = F(num, den)
                brute = any(F(a, b) ** 2 == x for a in range(0, 9) for b in range(1, 7))
                if brute:
                    self.assertTrue(NT.is_rational_square(x), x)
        self.assertFalse(NT.is_rational_square(F(-4)))
        self.assertFalse(NT.is_rational_square(F(2)))

    def test_size_limits_are_inconclusive_not_wrong(self):
        """Beyond the trial-division bound the helpers must say INCONCLUSIVE, never return a wrong factorization."""
        with self.assertRaises(NT.Inconclusive):
            NT.square_decomposition((2 ** 61 - 1) * (2 ** 89 - 1))          # product of two primes > TRIAL_LIMIT
        with self.assertRaises(NT.Inconclusive):
            NT.divisors(NT.TRIAL_LIMIT ** 2 + 1)


class MutationScanSurvivors(unittest.TestCase):
    """Tests written for specific survivors of the automated mutation scan (tools/mutation_scan.py, B6.3)."""

    def test_miller_rabin_against_trial_division(self):
        """numth-033..042: the Miller-Rabin loop is only reached by numbers with no prime factor <= 41."""
        def trial(n):
            if n < 2:
                return False
            d = 2
            while d * d <= n:
                if n % d == 0:
                    return False
                d += 1
            return True
        rng = random.Random(1101)
        nums = [rng.randint(43 ** 2, 10 ** 9) for _ in range(400)]
        nums += [43 * 47, 43 * 43, 1681 * 41 + 0, 2047, 3277, 4033, 4681, 8321, 561, 1105, 1729, 2465, 41041, 825265,
                 3215031751, 2147483647, 1000000007, 998244353, 2 ** 61 - 1, (2 ** 31 - 1) * (2 ** 13 - 1)]
        for n in nums:
            exp = trial(n) if n < 10 ** 10 else n in (2 ** 61 - 1,)
            self.assertEqual(NT.is_prime(n), exp, n)

    def test_qsqrt_sign_zero_parts(self):
        """qsqrt-012..024: a + b sqrt(d) with a = 0 or b = 0, and both signs."""
        for d in (2, 3, 5, 6, 7, 10):
            for v in (F(1, 3), F(-5, 2)):
                s = 1 if v > 0 else -1
                self.assertEqual(QS.sign(v, 0, d), s)
                self.assertEqual(QS.sign(0, v, d), s)
            self.assertEqual(QS.sign(0, 0, d), 0)
            self.assertEqual((QS.sign(1, 0, d), QS.sign(-1, 0, d), QS.sign(0, 1, d), QS.sign(0, -1, d)), (1, -1, 1, -1))  # qsqrt-012
            self.assertEqual(QS.sign(1, -1, d), -1)          # 1 - sqrt d < 0 for d >= 2
            self.assertEqual(QS.sign(-1, 1, d), 1)

    def test_interval_matrix_products_enclose(self):
        """interval-058/059: mat_vec and mat_mat must enclose exact products."""
        rng = random.Random(1102)
        for _ in range(60):
            n = rng.randint(1, 4)
            A = [[F(rng.randint(-6, 6), 3) for _ in range(n)] for _ in range(n)]
            v = [F(rng.randint(-6, 6), 2) for _ in range(n)]
            ivv = [Iv(x - F(1, 8), x + F(1, 8)) for x in v]
            out = mat_vec(A, ivv)
            exact = [sum(A[i][j] * v[j] for j in range(n)) for i in range(n)]
            self.assertTrue(all(o.contains(e) for o, e in zip(out, exact)))
            B = [[F(rng.randint(-6, 6), 5) for _ in range(n)] for _ in range(n)]
            AB = mat_mat(A, B)
            self.assertEqual(AB, [[Iv(sum(A[i][t] * B[t][j] for t in range(n))) for j in range(n)] for i in range(n)])

    def test_interior_subset_is_strict_on_both_sides(self):
        """interval-036/037."""
        self.assertFalse(Iv(F(1, 2), 1).subset_interior(Iv(0, 1)))
        self.assertFalse(Iv(0, F(1, 2)).subset_interior(Iv(0, 1)))
        self.assertTrue(Iv(F(1, 4), F(3, 4)).subset_interior(Iv(0, 1)))

    def test_misc_exact_helpers(self):
        self.assertEqual(P.lc(P.ZERO), 0)                                        # poly-007: lc is the LEADING coefficient
        self.assertEqual(P.lc((F(1), F(2), F(3))), 3)
        self.assertEqual(P.lc((F(5),)), 5)
        self.assertEqual(MPoly.const(3, 5).degrees(), [0, 0, 0])                 # mpoly-032
        self.assertEqual(MPoly(3).degrees(), [0, 0, 0])
        self.assertNotEqual(MPoly(2), MPoly(3))                                  # mpoly-016
        self.assertNotEqual(MPoly.const(2, 1), MPoly.const(2, 2))
        self.assertNotEqual(MPoly.const(1, 1), 1)
        with self.assertRaises(ValueError):                                      # mpoly-002
            MPoly(2, {(1,): 1})
        with self.assertRaises(ValueError):
            MPoly(2, {(1, -1): 1})
        self.assertEqual(MPoly.from_json({"nvars": 0, "terms": [[[], "5"]]}).ev([]), 5)   # mpoly-056
        with self.assertRaises(ValueError):
            MPoly.from_json({"nvars": -1, "terms": []})
        lo, hi = NT.sqrt_int_enclosure(49, 20)                                    # numth-062/063
        self.assertEqual((lo, hi), (7, 7))
        lo, hi = NT.sqrt_int_enclosure(50, 20)
        self.assertTrue(lo < hi and lo * lo < 50 < hi * hi)
        ae = AE.AEval((F(-2), F(0), F(1)), 1, 2)
        self.assertEqual(LA.rank_aeval([], ae), 0)                               # linalg-021
        self.assertEqual(LA.rank_aeval([[P.ZERO, P.ZERO]], ae), 0)

    def test_prove_nonneg_default_does_not_subdivide(self):
        """boxcheck-006: with the default max_depth = 0 a box needing subdivision is UNPROVEN, not PROVEN."""
        x = MPoly.var(1, 0)
        p = (x - MPoly.const(1, F(1, 2))) * (x - MPoly.const(1, F(1, 2))) + MPoly.const(1, F(1, 100))
        self.assertEqual(BX.prove_nonneg(p, [Iv(0, 1)], strict=True)[0], "UNPROVEN")
        self.assertEqual(BX.prove_nonneg(p, [Iv(0, 1)], strict=True, max_depth=8)[0], "PROVEN")

    def test_generator_check_rejections(self):
        """aeval-054..066: check_generator must reject bad intervals, endpoint roots and non-isolation."""
        ae = AE.AEval((F(-2), F(0), F(1)), 1, 2)                 # theta = sqrt 2
        h = (F(0), F(1))                                         # h(theta) = theta
        p_i = (F(-2), F(0), F(1))
        self.assertTrue(AE.check_generator(ae, h, p_i, 1, 2)[0])
        self.assertFalse(AE.check_generator(ae, h, p_i, 2, 1)[0])                  # a >= b
        self.assertFalse(AE.check_generator(ae, h, p_i, F(3, 2), F(3, 2))[0])      # a == b
        self.assertFalse(AE.check_generator(ae, h, (F(-1), F(0), F(1)), 1, 2)[0])  # endpoint is a root
        self.assertFalse(AE.check_generator(ae, h, p_i, -2, 2)[0])                 # two roots inside
        self.assertFalse(AE.check_generator(ae, h, (F(-3), F(0), F(1)), 1, 2)[0])  # p_i(h) != 0
        self.assertFalse(AE.check_generator(ae, (F(0), F(-1)), p_i, 1, 2)[0])      # -sqrt 2 not in (1, 2)


# ----------------------------------------------------------------------------------------------- M0 provenance
def _bundle(files):
    d = tempfile.mkdtemp(prefix="m0b_")
    import hashlib
    lines = []
    for name, data in files.items():
        p = os.path.join(d, *name.split("/"))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(data)
        lines.append(f"{hashlib.sha256(data).hexdigest()}  {name}\n")
    man = "".join(lines).encode()
    with open(os.path.join(d, "SHA256SUMS"), "wb") as f:
        f.write(man)
    return d, hashlib.sha256(man).hexdigest()


class M0FailurePaths(unittest.TestCase):
    def setUp(self):
        self.dirs = []

    def tearDown(self):
        M0._HOOK = None
        for d in self.dirs:
            shutil.rmtree(d, ignore_errors=True)

    def mk(self, files):
        d, dig = _bundle(files)
        self.dirs.append(d)
        return d, dig

    def test_good_bundle_passes_with_blank_lines(self):
        d, _ = self.mk({"a.txt": b"A", "sub/b.txt": b"B"})
        with open(os.path.join(d, "SHA256SUMS"), "ab") as f:
            f.write(b"\n\n")
        import hashlib
        with open(os.path.join(d, "SHA256SUMS"), "rb") as f:
            dig = hashlib.sha256(f.read()).hexdigest()
        rec, inp = M0.authenticate(d, anchor_digest=dig, return_inputs=True)
        self.assertEqual(rec["status"], "PASS")
        self.assertEqual(sorted(inp), ["a.txt", "sub/b.txt"])

    def test_missing_listed_file(self):
        d, dig = self.mk({"a.txt": b"A", "b.txt": b"B"})
        os.remove(os.path.join(d, "b.txt"))
        rec, inp = M0.authenticate(d, anchor_digest=dig, return_inputs=True)
        self.assertEqual((rec["status"], inp), ("FAIL", {}))
        self.assertIn("MISSING", [x["status"] for x in rec["files"]])

    def test_unreadable_file(self):
        d, dig = self.mk({"a.txt": b"A"})
        real_open = open
        target = os.path.realpath(os.path.join(d, "a.txt"))

        def fake_open(path, *a, **k):
            if os.path.realpath(path) == target:
                raise PermissionError("denied")
            return real_open(path, *a, **k)
        with mock.patch("builtins.open", fake_open):
            rec = M0.authenticate(d, anchor_digest=dig)
        self.assertEqual(rec["status"], "FAIL")
        self.assertEqual(rec["files"][0]["status"], "UNREADABLE")

    def test_file_deleted_during_read(self):
        d, dig = self.mk({"a.txt": b"A"})

        def hook(event, path):
            if event == "input_read":
                os.remove(path)
        M0._HOOK = hook
        rec = M0.authenticate(d, anchor_digest=dig)
        self.assertEqual(rec["status"], "FAIL")
        self.assertEqual(rec["files"][0]["status"], "CHANGED_DURING_READ")

    @unittest.skipIf(sys.platform.startswith("win"), "symlinks need privileges on Windows")
    def test_file_swapped_for_outside_link_after_read(self):
        d, dig = self.mk({"a.txt": b"A"})
        outside = tempfile.mkdtemp(prefix="m0out_")
        self.dirs.append(outside)
        with open(os.path.join(outside, "a.txt"), "wb") as f:
            f.write(b"A")

        def hook(event, path):
            if event == "input_read":
                os.remove(path)
                os.symlink(os.path.join(outside, "a.txt"), path)
        M0._HOOK = hook
        rec = M0.authenticate(d, anchor_digest=dig)
        self.assertEqual(rec["status"], "FAIL")
        self.assertEqual(rec["files"][0]["status"], "ESCAPES_BUNDLE")

    def test_empty_anchor_file(self):
        d, _ = self.mk({"a.txt": b"A"})
        af = tempfile.NamedTemporaryFile("w", delete=False, suffix=".txt")
        af.close()
        try:
            rec = M0.authenticate(d, anchor_file=af.name)
        finally:
            os.remove(af.name)
        self.assertEqual(rec["status"], "FAIL")
        self.assertIn("unreadable or empty", rec["reason"])

    def test_paths_on_different_drives_are_not_inside(self):
        with mock.patch("os.path.commonpath", side_effect=ValueError("different drives")):
            self.assertFalse(M0._inside("D:\\x", "C:\\bundle"))


# ----------------------------------------------------------------------------------------------- metamorphic, G-5
class MetamorphicG5(unittest.TestCase):
    def test_sub_boxes_of_certified_boxes_certify(self):
        """Monotonicity: a property proven on a box holds on every sub-box; the verifier must certify sub-boxes."""
        rng = random.Random(1001)
        leaves = [c for c in load_all("G5-B40-real-roots-a0sq") if c["objects"].get("D_method") == "sq"]
        for c in [leaves[i] for i in sorted(rng.sample(range(len(leaves)), 3))]:
            (m0, m1), (e0, e1), (t0, t1) = [[F(x) for x in iv] for iv in c["domain"]]
            for _ in range(2):
                fm, fe = sorted((F(rng.randint(0, 8), 8), F(rng.randint(0, 8), 8))), sorted((F(rng.randint(0, 8), 8), F(rng.randint(0, 8), 8)))
                if fm[0] == fm[1] or fe[0] == fe[1]:
                    continue
                sub = copy.deepcopy(c)
                sub["domain"] = [[str(m0 + (m1 - m0) * fm[0]), str(m0 + (m1 - m0) * fm[1])],
                                 [str(e0 + (e1 - e0) * fe[0]), str(e0 + (e1 - e0) * fe[1])], ["0", "1"]]
                self.assertEqual(MV.verify_one(sub, dict(sub["input_hashes"]))["verdict"], "CERTIFIED", sub["domain"])

    def test_key_order_and_whitespace_do_not_matter(self):
        c = load("G5-B28-spectral-parity")
        h0 = canon.sha256_bytes(canon.to_bytes(c))
        shuffled = json.loads(json.dumps(c, indent=7, sort_keys=False))

        def rev(o):
            if isinstance(o, dict):
                return {k: rev(o[k]) for k in reversed(list(o))}
            if isinstance(o, list):
                return [rev(x) for x in o]
            return o
        r = rev(shuffled)
        self.assertEqual(canon.sha256_bytes(canon.to_bytes(r)), h0)
        a, b = MV.verify_one(c, dict(c["input_hashes"])), MV.verify_one(r, dict(c["input_hashes"]))
        self.assertEqual((a["verdict"], a["certificate_sha256"]), (b["verdict"], b["certificate_sha256"]))


class IndependentRecheckB40(unittest.TestCase):
    def test_exact_points_inside_certified_boxes(self):
        """Re-check the B40 conclusion without Bernstein: at exact random rational points of the certified boxes, the
        certified Qhat = a2 y^2 + a1 y + a0 (y = x^2) must have a2 > 0, a1 < 0, a0 >= 0 and a1^2 - 4 a2 a0 >= 0, i.e.
        two real roots y >= 0, so all characteristic roots x are real."""
        rng = random.Random(1002)
        leaves = load_all("G5-B40-real-roots-a0sq")
        qh = MPoly.from_json(leaves[0]["objects"]["claimed_Qhat"])
        a2 = MPoly(4, {(0,) + e[1:]: c for e, c in qh.t.items() if e[0] == 4})
        a1 = MPoly(4, {(0,) + e[1:]: c for e, c in qh.t.items() if e[0] == 2})
        a0 = MPoly(4, {(0,) + e[1:]: c for e, c in qh.t.items() if e[0] == 0})
        n = 0
        for c in leaves:
            self.assertEqual(c["objects"]["claimed_Qhat"], leaves[0]["objects"]["claimed_Qhat"])
            (m0, m1), (e0, e1), (t0, t1) = [[F(x) for x in iv] for iv in c["domain"]]
            for _ in range(3):
                pt = [0, m0 + (m1 - m0) * F(rng.randint(0, 64), 64), e0 + (e1 - e0) * F(rng.randint(0, 64), 64),
                      t0 + (t1 - t0) * F(rng.randint(0, 64), 64)]
                A2, A1, A0 = a2.ev(pt), a1.ev(pt), a0.ev(pt)
                self.assertGreater(A2, 0, pt)
                self.assertLess(A1, 0, pt)
                self.assertGreaterEqual(A0, 0, pt)
                self.assertGreaterEqual(A1 * A1 - 4 * A2 * A0, 0, pt)
                n += 1
        self.assertGreaterEqual(n, 400)


# ----------------------------------------------------------------------------------------------- exhaustive fuzz
class ExhaustiveFieldFuzz(unittest.TestCase):
    def test_every_object_field_of_every_claim_type(self):
        """Replace each object field (one at a time) by None, "x" or []. The verifier must never raise, and may
        certify only if the certificate also certifies with that field deleted (i.e. the field is optional)."""
        samples = {}
        for fn in sorted(os.listdir(CERTS)):
            with open(os.path.join(CERTS, fn), "rb") as f:
                c = json.loads(f.read().decode("utf-8"))
            samples.setdefault(c["claim_type"], c)
        bad = []
        for ctype, base in sorted(samples.items()):
            ih = dict(base.get("input_hashes", {}))
            for key in sorted(base.get("objects", {})):
                deleted = copy.deepcopy(base)
                deleted["objects"].pop(key)
                optional = None
                for val in (None, "x", []):
                    c = copy.deepcopy(base)
                    c["objects"][key] = val
                    try:
                        r = MV.verify_one(c, ih)
                    except Exception as e:  # noqa: BLE001
                        bad.append((ctype, key, repr(val), f"raised {type(e).__name__}"))
                        continue
                    if r["verdict"] == "CERTIFIED":
                        if optional is None:
                            optional = MV.verify_one(deleted, ih)["verdict"] == "CERTIFIED"
                        if not optional:
                            bad.append((ctype, key, repr(val), "CERTIFIED with a garbled required field"))
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()

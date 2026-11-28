"""B6.2: property-based and differential tests of the verifier's exact-arithmetic core, plus robustness tests.

Everything a certificate verdict rests on (polynomial and matrix arithmetic, interval and Bernstein enclosures, Sturm
root counting, algebraic-number evaluation, tilings) is tested here on many random inputs against identities that must
hold, and (when SymPy is installed) against SymPy as an independent reference. All randomness uses fixed seeds, so
every run is identical. Stdlib-only tests always run; SymPy comparisons are skipped if SymPy is not installed.

These tests check the verifier's machinery, not the physics. A passing test is evidence, not proof.
"""
import copy
import glob
import json
import os
import random
import unittest
from fractions import Fraction as F
from unittest import mock

from gen43_trackb.mv import aeval as AE
from gen43_trackb.mv import boxcheck as BX
from gen43_trackb.mv import gpoly as GP
from gen43_trackb.mv import linalg as LA
from gen43_trackb.mv import numth as NT
from gen43_trackb.mv import poly as P
from gen43_trackb.mv import qsqrt as QS
from gen43_trackb.mv import verifier as MV
from gen43_trackb.mv.interval import Iv
from gen43_trackb.mv.mpoly import MPoly, bernstein_coeffs

try:
    import sympy as sp
except ImportError:  # pragma: no cover - SymPy is optional for the verifier
    sp = None

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(os.path.dirname(HERE), "stageb", "certificates")


def rq(rng, lo=-5, hi=5, den=4):
    return F(rng.randint(lo * den, hi * den), rng.randint(1, den))


def rpoly(rng, maxdeg=5):
    return P.norm([rq(rng) for _ in range(rng.randint(0, maxdeg) + 1)])


def rmpoly(rng, n=3, terms=6, maxexp=3):
    return MPoly(n, {tuple(rng.randint(0, maxexp) for _ in range(n)): rq(rng) for _ in range(rng.randint(0, terms))})


def rbox(rng, n=3):
    out = []
    for _ in range(n):
        a = rq(rng, -2, 2)
        out.append(Iv(a, a + F(rng.randint(1, 8), 4)))
    return out


def grid_points(box, k=3):
    pts = [()]
    for iv in box:
        pts = [p + (iv.lo + (iv.hi - iv.lo) * F(i, k),) for p in pts for i in range(k + 1)]
    return pts


# ----------------------------------------------------------------------------------------------- univariate polys
class UnivariatePolyProperties(unittest.TestCase):
    def test_division_identity(self):
        rng = random.Random(101)
        for _ in range(300):
            p, q = rpoly(rng, 7), rpoly(rng, 4)
            if not q:
                continue
            quo, rem = P.divmod_(p, q)
            self.assertEqual(P.add(P.mul(q, quo), rem), p)
            self.assertLess(P.deg(rem), P.deg(q))

    def test_gcd_and_xgcd(self):
        rng = random.Random(102)
        for _ in range(200):
            c = rpoly(rng, 2)
            a, b = P.mul(rpoly(rng, 3), c), P.mul(rpoly(rng, 3), c)
            if not a or not b:
                continue
            g = P.gcd(a, b)
            self.assertEqual(P.rem(a, g), P.ZERO)
            self.assertEqual(P.rem(b, g), P.ZERO)
            if c and P.deg(c) >= 0:
                self.assertEqual(P.rem(g, P.monic(c)) if P.deg(g) >= P.deg(c) else P.ZERO, P.ZERO)
            g2, s, t = P.xgcd(a, b)                           # documented order: (g, s, t), g monic
            self.assertEqual(P.add(P.mul(s, a), P.mul(t, b)), g2)
            self.assertEqual(g2, P.monic(g))

    def test_eval_is_ring_homomorphism_and_compose(self):
        rng = random.Random(103)
        for _ in range(200):
            p, q, x = rpoly(rng), rpoly(rng, 3), rq(rng)
            self.assertEqual(P.ev(P.mul(p, q), x), P.ev(p, x) * P.ev(q, x))
            self.assertEqual(P.ev(P.add(p, q), x), P.ev(p, x) + P.ev(q, x))
            self.assertEqual(P.ev(P.compose(p, q), x), P.ev(p, P.ev(q, x)))

    def test_derivative_product_rule(self):
        rng = random.Random(104)
        for _ in range(200):
            p, q = rpoly(rng), rpoly(rng)
            self.assertEqual(P.deriv(P.mul(p, q)), P.add(P.mul(P.deriv(p), q), P.mul(p, P.deriv(q))))

    def test_sturm_counts_known_roots(self):
        """p = c * prod (x - r_i) with distinct rational roots: Sturm counts in (a, b) must equal the brute count."""
        rng = random.Random(105)
        for _ in range(200):
            roots = sorted({F(rng.randint(-40, 40), rng.randint(1, 6)) for _ in range(rng.randint(1, 6))})
            p = (F(rng.choice([-3, -1, 1, 2])),)
            for r in roots:
                p = P.mul(p, (-r, F(1)))
            a, b = sorted((rq(rng, -8, 8, 7), rq(rng, -8, 8, 7)))
            if a == b or P.ev(p, a) == 0 or P.ev(p, b) == 0:
                continue
            self.assertEqual(P.count_roots_open(p, a, b), sum(1 for r in roots if a < r < b), (roots, a, b))

    def test_squarefree_part_drops_repeats(self):
        rng = random.Random(106)
        for _ in range(100):
            f, g = rpoly(rng, 2), rpoly(rng, 2)
            if P.deg(f) < 1 or P.deg(g) < 1:
                continue
            p = P.mul(P.mul(f, f), g)
            sf = P.squarefree_part(p)
            self.assertTrue(P.is_squarefree(sf))
            self.assertEqual(P.rem(p, sf), P.ZERO)

    @unittest.skipIf(sp is None, "SymPy not installed")
    def test_real_root_count_matches_sympy(self):
        rng = random.Random(107)
        x = sp.Symbol("x")
        for _ in range(60):
            p = P.squarefree_part(rpoly(rng, 6))
            if P.deg(p) < 1:
                continue
            a, b = sorted((rq(rng, -6, 6, 5), rq(rng, -6, 6, 5)))
            if a == b or P.ev(p, a) == 0 or P.ev(p, b) == 0:
                continue
            sp_p = sp.Poly(sum(sp.Rational(c.numerator, c.denominator) * x ** i for i, c in enumerate(p)), x)
            ref = sp_p.count_roots(sp.Rational(a.numerator, a.denominator), sp.Rational(b.numerator, b.denominator))
            self.assertEqual(P.count_roots_open(p, a, b), ref)


# ----------------------------------------------------------------------------------------------- multivariate polys
class MultivariatePolyProperties(unittest.TestCase):
    def test_ring_axioms(self):
        rng = random.Random(201)
        for _ in range(150):
            a, b, c = rmpoly(rng), rmpoly(rng), rmpoly(rng)
            self.assertEqual((a * b) * c, a * (b * c))
            self.assertEqual(a * (b + c), a * b + a * c)
            self.assertEqual(a * b, b * a)
            self.assertTrue((a - a).is_zero())

    def test_exact_division_inverts_multiplication(self):
        rng = random.Random(202)
        for _ in range(150):
            a, b = rmpoly(rng), rmpoly(rng)
            if b.is_zero():
                continue
            self.assertEqual((a * b).exact_div(b), a)

    def test_exact_division_rejects_non_multiples(self):
        x, y = MPoly.var(2, 0), MPoly.var(2, 1)
        with self.assertRaises(ArithmeticError):
            (x * x + y).exact_div(x)

    def test_evaluation_homomorphism(self):
        rng = random.Random(203)
        for _ in range(150):
            a, b = rmpoly(rng), rmpoly(rng)
            pt = [rq(rng) for _ in range(3)]
            self.assertEqual((a * b).ev(pt), a.ev(pt) * b.ev(pt))
            self.assertEqual((a + b).ev(pt), a.ev(pt) + b.ev(pt))

    def test_interval_extension_encloses_values(self):
        """Soundness of ev_iv: every exact value at a point of the box lies in the interval extension."""
        rng = random.Random(204)
        for _ in range(120):
            p, box = rmpoly(rng), rbox(rng)
            enc = p.ev_iv(box)
            for pt in grid_points(box, 2):
                self.assertTrue(enc.contains(p.ev(pt)), (p.t, box, pt))

    def test_bernstein_range_encloses_values(self):
        """Soundness of the Bernstein enclosure (the basis of every box proof): min(b) <= p <= max(b) on the box."""
        rng = random.Random(205)
        for _ in range(120):
            p, box = rmpoly(rng), rbox(rng)
            coeffs, _ = bernstein_coeffs(p, box)
            lo, hi = min(coeffs.values()), max(coeffs.values())
            for pt in grid_points(box, 3):
                v = p.ev(pt)
                self.assertTrue(lo <= v <= hi, (p.t, box, pt, v, lo, hi))

    def test_affine_substitution(self):
        rng = random.Random(206)
        for _ in range(100):
            p, box = rmpoly(rng), rbox(rng)
            q = p.affine_sub(box)
            for t in grid_points([Iv(0, 1)] * 3, 2):
                x = [iv.lo + (iv.hi - iv.lo) * ti for iv, ti in zip(box, t)]
                self.assertEqual(q.ev(t), p.ev(x))

    @unittest.skipIf(sp is None, "SymPy not installed")
    def test_product_matches_sympy(self):
        rng = random.Random(207)
        X = sp.symbols("a b c")

        def to_sp(p):
            return sp.expand(sum(sp.Rational(c.numerator, c.denominator) * sp.Mul(*[v ** k for v, k in zip(X, e)])
                                 for e, c in p.t.items()))
        for _ in range(60):
            a, b = rmpoly(rng), rmpoly(rng)
            self.assertEqual(sp.expand(to_sp(a * b) - to_sp(a) * to_sp(b)), 0)


# ----------------------------------------------------------------------------------------------- box proofs, tilings
class BoxProofSoundness(unittest.TestCase):
    def test_prove_nonneg_never_wrong(self):
        """PROVEN must mean nonnegative at every sampled exact point; REFUTED must come with a real counterexample."""
        rng = random.Random(301)
        seen = {"PROVEN": 0, "REFUTED": 0, "UNPROVEN": 0}
        for i in range(200):
            p, box = rmpoly(rng, 2, 5, 2), rbox(rng, 2)
            if i % 3 == 0:                       # shift up so that a fair share is provable
                p = p + MPoly.const(2, 40)
            st, info = BX.prove_nonneg(p, box, strict=bool(i % 2), max_depth=3)
            seen[st] += 1
            if st == "PROVEN":
                for pt in grid_points(box, 4):
                    v = p.ev(pt)
                    self.assertTrue(v > 0 if i % 2 else v >= 0, (p.t, box, pt, v))
            elif st == "REFUTED":
                pt = [F(x) for x in info["point"]]
                self.assertTrue(all(iv.lo <= x <= iv.hi for iv, x in zip(box, pt)))
                v = p.ev(pt)
                self.assertTrue(v <= 0 if i % 2 else v < 0)
        self.assertGreater(seen["PROVEN"], 10)
        self.assertGreater(seen["REFUTED"], 10)

    def test_sum_of_squares_plus_one_is_proven(self):
        x, y = MPoly.var(2, 0), MPoly.var(2, 1)
        p = (x - y) * (x - y) + (x + MPoly.const(2, F(1, 2))) * (x + MPoly.const(2, F(1, 2))) + MPoly.const(2, 1)
        self.assertEqual(BX.prove_nonneg(p, [Iv(-3, 3), Iv(-3, 3)], strict=True, max_depth=8)[0], "PROVEN")

    def test_tiling_accepts_partitions_and_rejects_defects(self):
        rng = random.Random(302)
        for _ in range(60):
            rect = [Iv(0, 1), Iv(0, 1)]
            xs = sorted({F(0), F(1)} | {F(rng.randint(1, 9), 10) for _ in range(rng.randint(0, 3))})
            ys = sorted({F(0), F(1)} | {F(rng.randint(1, 9), 10) for _ in range(rng.randint(0, 3))})
            leaves = [[Iv(xs[i], xs[i + 1]), Iv(ys[j], ys[j + 1])] for i in range(len(xs) - 1) for j in range(len(ys) - 1)]
            self.assertTrue(BX.check_tiling(rect, leaves)[0])
            if len(leaves) > 1:
                self.assertFalse(BX.check_tiling(rect, leaves[1:])[0])          # gap
                self.assertFalse(BX.check_tiling(rect, leaves + [leaves[0]])[0])  # overlap
            self.assertFalse(BX.check_tiling(rect, leaves + [[Iv(F(1, 2), F(3, 2)), Iv(0, 1)]])[0])  # outside


# ----------------------------------------------------------------------------------------------- intervals
class IntervalSoundness(unittest.TestCase):
    def test_operations_enclose_pointwise_results(self):
        rng = random.Random(401)
        for _ in range(300):
            a, b = sorted((rq(rng), rq(rng))), sorted((rq(rng), rq(rng)))
            A, B = Iv(*a), Iv(*b)
            n = rng.randint(0, 4)
            for x in (a[0], a[1], (a[0] + a[1]) / 2):
                for y in (b[0], b[1], (b[0] + b[1]) / 2):
                    self.assertTrue((A + B).contains(x + y))
                    self.assertTrue((A - B).contains(x - y))
                    self.assertTrue((A * B).contains(x * y))
                self.assertTrue((A ** n).contains(x ** n))


# ----------------------------------------------------------------------------------------------- matrices
def rgauss(rng):
    return (rq(rng, -3, 3, 3), rq(rng, -3, 3, 3))


def gmat(rng, r, c):
    return [[rgauss(rng) for _ in range(c)] for _ in range(r)]


class MatrixProperties(unittest.TestCase):
    def test_det_multiplicative_and_cofactor_agrees(self):
        rng = random.Random(501)
        for _ in range(80):
            n = rng.randint(1, 4)
            A, B = gmat(rng, n, n), gmat(rng, n, n)
            dA, dB, dAB = GP.const_det(A), GP.const_det(B), GP.const_det(GP.const_mul(A, B))
            self.assertEqual(dAB, GP.gmul(dA, dB))
            cof = GP.det_cofactor([[GP.GPoly.const(1, z) for z in row] for row in A])
            self.assertEqual(GP.gpoly_eval(cof, [0]), dA)

    def test_inverse(self):
        rng = random.Random(502)
        for _ in range(80):
            n = rng.randint(1, 5)
            A = gmat(rng, n, n)
            if GP.const_det(A) == (F(0), F(0)):
                with self.assertRaises(ZeroDivisionError):
                    GP.const_inverse(A)
                continue
            I = GP.const_mul(A, GP.const_inverse(A))
            self.assertEqual(I, [[(F(int(i == j)), F(0)) for j in range(n)] for i in range(n)])

    def test_rank_of_constructed_low_rank_products(self):
        """rank(U V) for U (n x k), V (k x m) built with known rank k: generic random factors have full rank k,
        checked by the invertible k x k minors; rank is invariant under invertible row/column operations."""
        rng = random.Random(503)
        for _ in range(80):
            n, m, k = rng.randint(2, 6), rng.randint(2, 6), rng.randint(1, 4)
            k = min(k, n, m)
            U, V = gmat(rng, n, k), gmat(rng, k, m)
            if GP.const_det(U[:k]) == (F(0), F(0)) or GP.const_det([row[:k] for row in V]) == (F(0), F(0)):
                continue
            M = GP.const_mul(U, V)
            self.assertEqual(GP.const_rank(M), k)
            S = gmat(rng, n, n)
            if GP.const_det(S) != (F(0), F(0)):
                self.assertEqual(GP.const_rank(GP.const_mul(S, M)), k)

    def test_rational_det_and_rank(self):
        rng = random.Random(504)
        for _ in range(80):
            n = rng.randint(1, 5)
            A = [[rq(rng) for _ in range(n)] for _ in range(n)]
            B = [[rq(rng) for _ in range(n)] for _ in range(n)]
            AB = [[sum(A[i][t] * B[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
            self.assertEqual(LA.det_q(AB), LA.det_q(A) * LA.det_q(B))
            self.assertEqual(LA.rank_q(A) == n, LA.det_q(A) != 0)

    @unittest.skipIf(sp is None, "SymPy not installed")
    def test_gaussian_det_matches_sympy(self):
        rng = random.Random(505)
        for _ in range(40):
            n = rng.randint(1, 5)
            A = gmat(rng, n, n)
            S = sp.Matrix([[sp.Rational(a.numerator, a.denominator) + sp.I * sp.Rational(b.numerator, b.denominator)
                            for a, b in row] for row in A])
            d = GP.const_det(A)
            ref = sp.expand(S.det())
            self.assertEqual(sp.Rational(d[0].numerator, d[0].denominator), sp.re(ref))
            self.assertEqual(sp.Rational(d[1].numerator, d[1].denominator), sp.im(ref))
            self.assertEqual(GP.const_rank(A), S.rank())


# ----------------------------------------------------------------------------------------------- algebraic numbers
class AlgebraicNumberProperties(unittest.TestCase):
    def test_sqrt2_basics_even_with_reducible_defining_poly(self):
        """theta = sqrt 2 given by (x^2 - 2)(x - 3), interval (1, 2): no irreducibility is assumed."""
        p = P.mul((F(-2), F(0), F(1)), (F(-3), F(1)))
        ae = AE.AEval(p, 1, 2)
        self.assertTrue(ae.is_zero((F(-2), F(0), F(1))))
        self.assertFalse(ae.is_zero((F(-3), F(1))))
        self.assertEqual(ae.sign((F(-7, 5), F(1))), 1)      # sqrt 2 > 1.4
        self.assertEqual(ae.sign((F(-71, 50), F(1))), -1)   # sqrt 2 < 1.42
        M = [[P.ONE, (F(0), F(1))], [(F(0), F(1)), (F(2),)]]   # det = 2 - theta^2 = 0
        self.assertEqual(LA.rank_aeval(M, ae), 1)

    def test_inverse_and_multiplication(self):
        rng = random.Random(601)
        p = (F(-5), F(0), F(0), F(1))            # theta = 5^(1/3)
        ae = AE.AEval(p, 1, 2)
        for _ in range(100):
            f = rpoly(rng, 4)
            if ae.is_zero(f):
                continue
            prod = ae.mul(f, ae.inverse(f))
            self.assertTrue(ae.is_zero(P.sub(prod, P.ONE)))

    def test_enclosure_contains_numeric_value(self):
        ae = AE.AEval((F(-2), F(0), F(1)), 1, 2)
        enc = ae.enclose((F(0), F(1)), F(1, 10 ** 12))
        self.assertTrue(enc.lo <= F(14142135623730951, 10 ** 16) <= enc.hi)
        self.assertLess(enc.hi - enc.lo, F(1, 10 ** 10))

    def test_non_isolating_interval_is_rejected(self):
        with self.assertRaises(AE.AEvalError):
            AE.AEval((F(-1), F(0), F(1)), -2, 2)                 # two roots in (-2, 2)
        with self.assertRaises(AE.AEvalError):
            AE.AEval((F(-1), F(0), F(1)), 1, 2)                  # endpoint is a root


# ----------------------------------------------------------------------------------------------- number theory
class NumberTheoryProperties(unittest.TestCase):
    def test_square_decomposition(self):
        rng = random.Random(701)
        for _ in range(300):
            n = rng.randint(1, 10 ** 6)
            k, d = NT.square_decomposition(n)
            self.assertEqual(k * k * d, n)
            self.assertTrue(all(d % (q * q) for q in range(2, int(d ** 0.5) + 2)))

    def test_sqrt_enclosure_and_qsqrt_sign(self):
        rng = random.Random(702)
        for _ in range(200):
            d = rng.randint(2, 10 ** 5)
            lo, hi = NT.sqrt_int_enclosure(d, 40)
            self.assertTrue(lo * lo <= d <= hi * hi)
            self.assertLessEqual(hi - lo, F(1, 2 ** 40))
            if NT.is_squarefree_int(d) and not NT.is_rational_square(d):
                a, b = rq(rng), rq(rng)
                s = QS.sign(a, b, d)
                v_lo, v_hi = a + b * (lo if b >= 0 else hi), a + b * (hi if b >= 0 else lo)
                if v_lo > 0:
                    self.assertEqual(s, 1)
                elif v_hi < 0:
                    self.assertEqual(s, -1)

    def test_qsqrt_normalize(self):
        rng = random.Random(703)
        for _ in range(200):
            rho = F(rng.randint(1, 5000), rng.randint(1, 500))
            out = QS.normalize(rho)
            if out[0] == "QQ":
                self.assertEqual(out[1] * out[1], rho)
            else:
                _, d, f = out
                self.assertEqual(f * f * d, rho)
                self.assertTrue(NT.is_squarefree_int(d))


# ----------------------------------------------------------------------------------------------- verifier robustness
def _load_certs():
    out = {}
    for fn in sorted(os.listdir(CERTS)):
        with open(os.path.join(CERTS, fn), "rb") as f:
            c = json.loads(f.read().decode("utf-8"))
        out.setdefault(c["claim_type"], c)          # one certificate per claim type
    return out


FAST_TYPES = None


class VerifierRobustness(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.samples = _load_certs()

    def test_structural_corruption_never_crashes_or_certifies(self):
        """For one certificate of each claim type, structural corruptions (missing / wrong-typed fields) must give a
        verdict in {ERROR, REFUTED, INCONCLUSIVE} and never raise or certify."""
        rng = random.Random(801)
        corruptions = [
            ("drop objects", lambda c: c.pop("objects")),
            ("objects not a dict", lambda c: c.__setitem__("objects", [])),
            ("drop claim_type", lambda c: c.pop("claim_type")),
            ("unknown claim_type", lambda c: c.__setitem__("claim_type", "g5_nonexistent")),
            ("wrong schema", lambda c: c.__setitem__("schema_version", "gen43-cert/0")),
            ("representation swapped", lambda c: c.__setitem__("coefficient_representation",
                {"type": "QQ"} if c["coefficient_representation"].get("type") != "QQ" else {"type": "QQI"})),
            ("drop a random object key", lambda c: c["objects"].pop(rng.choice(sorted(c["objects"])))),
            ("random object value -> 'x'", lambda c: c["objects"].__setitem__(rng.choice(sorted(c["objects"])), "x")),
            ("random object value -> None", lambda c: c["objects"].__setitem__(rng.choice(sorted(c["objects"])), None)),
        ]
        bad = []
        for ctype, base in sorted(self.samples.items()):
            for name, fn in corruptions:
                c = copy.deepcopy(base)
                try:
                    fn(c)
                except (KeyError, IndexError):
                    continue
                try:
                    r = MV.verify_one(c, dict(base.get("input_hashes", {})))
                except Exception as e:  # noqa: BLE001
                    bad.append((ctype, name, f"raised {type(e).__name__}: {e}"))
                    continue
                if r["verdict"] not in ("ERROR", "REFUTED", "INCONCLUSIVE"):
                    # a dropped/None-d optional field (e.g. an optional claim) may legitimately still certify
                    if not (name.startswith("drop a random") or name.startswith("random object value")):
                        bad.append((ctype, name, r["verdict"]))
        self.assertEqual(bad, [])

    def test_unknown_handler_verdict_is_error(self):
        """B6.2 guard: a handler returning an unknown verdict string (e.g. a typo) yields ERROR, never that string."""
        c = copy.deepcopy(self.samples["g5_clifford"])
        with mock.patch.dict(MV.HANDLERS, {"g5_clifford": lambda cert, rep: ("CERTIFED", "typo", {})}):
            r = MV.verify_one(c, dict(c["input_hashes"]))
        self.assertEqual(r["verdict"], "ERROR")
        self.assertIn("unknown verdict", r["reason"])

    def test_verification_is_repeatable_and_cache_safe(self):
        """Verifying A, then certificates of other models/backgrounds, then A again must give identical results
        (guards against stale caches between models)."""
        pick = [self.samples[t] for t in ("g5_clifford", "g5_dispersion") if t in self.samples]
        others = []
        for fn in sorted(glob.glob(os.path.join(CERTS, "G5-B35-*.json")))[:2]:
            with open(fn, "rb") as f:
                others.append(json.loads(f.read().decode("utf-8")))
        first = [MV.verify_one(c, dict(c["input_hashes"])) for c in pick]
        for c in others:
            MV.verify_one(c, dict(c["input_hashes"]))
        again = [MV.verify_one(c, dict(c["input_hashes"])) for c in pick]
        self.assertEqual(first, again)

    def test_batch_order_independence(self):
        certs = []
        for fn in sorted(glob.glob(os.path.join(CERTS, "G5-B0[0-4]*.json"))):
            with open(fn, "rb") as f:
                certs.append(json.loads(f.read().decode("utf-8")))
        ih = dict(certs[0]["input_hashes"])
        a = MV.verify_batch(certs, ih)
        rev = MV.verify_batch(list(reversed(certs)), ih)
        va = {r["claim_id"]: r["verdict"] for r in a["results"]}
        vr = {r["claim_id"]: r["verdict"] for r in rev["results"]}
        self.assertEqual(va, vr)
        self.assertEqual(a["batch_structure_status"], rev["batch_structure_status"])


class StageADownstreamInequality(unittest.TestCase):
    def test_false_downstream_inequality_is_refuted(self):
        """B6.2: the downstream-inequality check (verifier._check_ineqs) had no failing fixture."""
        from gen43_trackb import fixtures as FX
        c = next(f["certificate"] for f in FX.build() if f["certificate"]["claim_id"] == "C6-correct-enclosure")
        c = copy.deepcopy(c)
        self.assertEqual(MV.verify_one(c)["verdict"], "CERTIFIED")
        c["inequalities"] = [{"bound": "hi", "op": "<", "value": "1"}]      # hi = 1, so "hi < 1" is false
        r = MV.verify_one(c)
        self.assertEqual(r["verdict"], "REFUTED")
        self.assertIn("downstream inequality", r["reason"])


if __name__ == "__main__":
    unittest.main()

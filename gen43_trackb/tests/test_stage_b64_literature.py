"""B6.4: tests suggested by the published literature (authorized by the owner 2026-11-27 for the test suite only).

Each group reproduces, inside our own code, a structure that a published paper states for the minimally coupled /
Einstein-Maxwell Rarita-Schwinger system or for the verification methods we use. They check our machinery and the
internal consistency of the G-5 objects; they are not new physics claims and not human review.

  L1  gamma identity  det[gamma^mu (a_mu + gamma5 b_mu)] = (a+b)^2 (a-b)^2   (arXiv:2606.17139, eq. 15),
      with gamma^0..3 = Gamma^0..3 and gamma5 = Gamma^4 (our representation has Gamma^0 Gamma^1 Gamma^2 Gamma^3 = -i Gamma^4).
  L2  closed form of S^0 in the Clifford basis and of d0 = det S^0 as a product of four factors; consequence: the
      set d0 = 0 does not depend on tau (ray mode) -- the analogue of eq. 16 of the same paper for G-5.
  L3  constraint count (Deser-Pascalutsa-Waldron, hep-th/0003011): R0 removes 4 of the 16 components; L(xi) has rank 4,
      and changing pi' moves exactly 4 eigenvalues of P (to +-pi'|xi|, each double) and fixes the other 12.
  L4  Jordan structure from singular-value scaling (arXiv:1707.05011): an order-delta^2 singular value of
      P - (lam + delta) I marks a 2x2 Jordan block; checked at every B36/B37/B41 point plus controls.
  L5  Bernstein certification (Garloff; arXiv:2610.20701): soundness (never PROVEN when a root is in the box),
      completeness for strictly positive polynomials, and the subdivision enclosure property.

L1, L2 (M-V part) and L5 are stdlib only. L2 (SymPy part), L3 and L4 need SymPy + mpmath and are skipped without them.
Fixed seeds; every run is identical.
"""
import importlib
import os
import random
import sys
import unittest
from fractions import Fraction as F
from itertools import product

from gen43_trackb.mv import boxcheck as BX
from gen43_trackb.mv import g5 as MG
from gen43_trackb.mv.gpoly import GPoly, const_det, gmul, madd, mconst, mscale, mzero
from gen43_trackb.mv.interval import Iv
from gen43_trackb.mv.mpoly import MPoly, bernstein_coeffs

try:
    import mpmath as mp
    import sympy as sp
    HAVE_SYMPY = True
except ImportError:   # pragma: no cover
    HAVE_SYMPY = False

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools")
# L4 needs tools/ next to gen43_trackb/ (absent in the planted-bug runner's package-only snapshot -> skipped there)
HAVE_SVTOOL = HAVE_SYMPY and all(os.path.exists(os.path.join(TOOLS, f))
                                 for f in ("g5_svscaling.py", "g5_crosscheck_16d.py"))

Z = (F(0), F(0))
ONE = (F(1), F(0))
I1 = (F(0), F(1))


def cmm(A, B):
    return MG._cm(A, B)


def cadd(A, B):
    return MG._cadd(A, B)


def cs(A, s):
    return MG._cs(A, s)


ID4 = MG.ID4
G = MG.GAMMA


# ---------------------------------------------------------------- L1
class TestL1GammaIdentity(unittest.TestCase):
    def test_gamma0123_is_minus_i_gamma4(self):
        prod = cmm(cmm(cmm(G[0], G[1]), G[2]), G[3])
        self.assertEqual(prod, cs(G[4], (F(0), F(-1))))
        five = cmm(prod, G[4])
        self.assertEqual(five, cs(ID4, (F(0), F(-1))))

    def test_gamma4_squares_to_one_and_anticommutes(self):
        self.assertEqual(cmm(G[4], G[4]), ID4)
        for k in range(4):
            self.assertEqual(cadd(cmm(G[k], G[4]), cmm(G[4], G[k])), MG.Z4)

    def test_published_identity_exact_random_rationals(self):
        rng = random.Random(2606)
        eta = [-1, 1, 1, 1]

        def sq(v):
            return sum(eta[k] * v[k] * v[k] for k in range(4))
        for _ in range(25):
            a = [F(rng.randint(-9, 9), rng.randint(1, 7)) for _ in range(4)]
            b = [F(rng.randint(-9, 9), rng.randint(1, 7)) for _ in range(4)]
            M = MG.Z4
            for k in range(4):
                inner = cadd(cs(ID4, (a[k], F(0))), cs(G[4], (b[k], F(0))))
                M = cadd(M, cmm(G[k], inner))
            want = sq([x + y for x, y in zip(a, b)]) * sq([x - y for x, y in zip(a, b)])
            self.assertEqual(const_det(M), (want, F(0)))

    def test_const_det_with_forced_pivot_swaps(self):
        """const_det (used for L1) against cofactor expansion on Gaussian-rational matrices whose leading entries are 0,
        so elimination must swap rows (the gamma cases alone never force a swap)."""
        from gen43_trackb.mv.gpoly import det_cofactor
        rng = random.Random(15)
        for _ in range(20):
            M = [[(F(rng.randint(-4, 4), rng.randint(1, 3)), F(rng.randint(-4, 4), rng.randint(1, 3)))
                  for _ in range(4)] for _ in range(4)]
            M[0][0] = Z
            M[1][1] = Z if rng.random() < 0.5 else M[1][1]
            want = det_cofactor([[GPoly.const(1, x) for x in row] for row in M]).t.get((0,), Z)
            self.assertEqual(const_det(M), want)
        P = [[Z, ONE, Z, Z], [ONE, Z, Z, Z], [Z, Z, Z, ONE], [Z, Z, ONE, Z]]      # two swaps: det = +1
        self.assertEqual(const_det(P), ONE)
        P3 = [[Z, ONE, Z, Z], [Z, Z, ONE, Z], [ONE, Z, Z, Z], [Z, Z, Z, ONE]]     # 3-cycle: det = +1
        self.assertEqual(const_det(P3), ONE)
        P1 = [[Z, ONE, Z, Z], [ONE, Z, Z, Z], [Z, Z, ONE, Z], [Z, Z, Z, ONE]]     # one swap: det = -1
        self.assertEqual(const_det(P1), (F(-1), F(0)))

    def test_identity_detects_wrong_gamma5(self):
        """Control: with gamma5 replaced by Gamma^0 (not anticommuting with gamma^0) the identity must fail."""
        a = [F(1), F(2), F(-1), F(3)]
        b = [F(2), F(-1), F(1), F(1, 2)]
        M = MG.Z4
        for k in range(4):
            M = cadd(M, cmm(G[k], cadd(cs(ID4, (a[k], F(0))), cs(G[0], (b[k], F(0))))))
        sq = lambda v: -v[0] ** 2 + v[1] ** 2 + v[2] ** 2 + v[3] ** 2  # noqa: E731
        want = sq([x + y for x, y in zip(a, b)]) * sq([x - y for x, y in zip(a, b)])
        self.assertNotEqual(const_det(M), (want, F(0)))


# ---------------------------------------------------------------- L2
def s0_parts(mdl):
    """(s, g, c12, c34) as GPolys in the model's base ring (general mode)."""
    V, n = mdl.V, mdl.n
    m, lt, eps = V["m"], V["lt"], V["eps"]
    b1, b2 = mdl.b1, mdl.b2
    lt2, m2 = lt * lt, m * m
    s = lt2.scale((F(0), -b1 * b2 / 6))
    g = lt2.scale((b1 ** 2 + b2 ** 2) / 24) - GPoly.const(n, (b1 ** 2 + b2 ** 2) / 2) - m2.scale(F(4, 3))
    elm = eps * lt * m
    return s, g, elm.scale(-b2 / 3), elm.scale(-b1 / 3)


def sign_kappa():
    """sigma0 * sigma12 * sigma34 on a common eigenvector, derived from Gamma^0 Gamma^12 Gamma^34 = c I."""
    prod = cmm(cmm(cmm(cmm(G[0], G[1]), G[2]), G[3]), G[4])
    c = prod[0][0]
    # Gamma^0, Gamma^12, Gamma^34 each have eigenvalues i*sigma; product i^3 sigma0 sigma12 sigma34 = -i * kappa
    assert prod == cs(ID4, c) and c[0] == 0
    return int(-c[1])          # c = -i * kappa  ->  kappa = -Im(c)


class TestL2DetS0ClosedForm(unittest.TestCase):
    PAIRS = [(F(1), F(1, 3)), (F(2), F(5, 7)), (F(-3, 4), F(1, 2))]

    def test_s0_clifford_decomposition(self):
        for b1, b2 in self.PAIRS:
            mdl = MG.Model("general", b1, b2)
            n = mdl.n
            s, g, c12, c34 = s0_parts(mdl)
            want = madd(madd(madd(mscale(mconst(n, ID4), s), mscale(mconst(n, G[0]), g)),
                             mscale(mconst(n, cmm(G[1], G[2])), c12)), mscale(mconst(n, cmm(G[3], G[4])), c34))
            diff = madd(want, mdl.S_base[0], (F(-1), F(0)))
            self.assertTrue(all(x.is_zero() for row in diff for x in row), (b1, b2))

    def test_basis_elements_commute(self):
        B = [G[0], cmm(G[1], G[2]), cmm(G[3], G[4])]
        for X in B:
            for Y in B:
                self.assertEqual(cmm(X, Y), cmm(Y, X))

    def test_kappa_is_plus_one(self):
        self.assertEqual(sign_kappa(), 1)

    def test_d0_is_product_of_four_factors(self):
        kap = sign_kappa()
        for b1, b2 in self.PAIRS:
            mdl = MG.Model("general", b1, b2)
            s, g, c12, c34 = s0_parts(mdl)
            prod = GPoly.const(mdl.n, 1)
            for s0, s12 in product((1, -1), repeat=2):
                lin = g.scale(s0) + c12.scale(s12) + c34.scale(kap * s0 * s12)
                prod = prod * (s + lin.scale(I1))
            self.assertTrue((prod - mdl.d0_base).is_zero(), (b1, b2))

    def test_wrong_kappa_fails(self):
        """Control: the opposite sign choice must not reproduce d0."""
        mdl = MG.Model("general", F(1), F(1, 3))
        s, g, c12, c34 = s0_parts(mdl)
        prod = GPoly.const(mdl.n, 1)
        for s0, s12 in product((1, -1), repeat=2):
            prod = prod * (s + (g.scale(s0) + c12.scale(s12) + c34.scale(-s0 * s12)).scale(I1))
        self.assertFalse((prod - mdl.d0_base).is_zero())

    def test_each_factor_is_i_times_real(self):
        mdl = MG.Model("general", F(1), F(1, 3))
        s, g, c12, c34 = s0_parts(mdl)
        for s0, s12 in product((1, -1), repeat=2):
            f = s + (g.scale(s0) + c12.scale(s12) + c34.scale(s0 * s12)).scale(I1)
            self.assertTrue(f.re().is_zero())

    def test_ray_mode_d0_independent_of_tau(self):
        mdl = MG.Model("ray", 1, F(1, 3), F(823, 142944))
        d0 = mdl.to_ray(mdl.d0_base)
        self.assertFalse(d0.is_zero())
        self.assertTrue(all(e[3] == 0 for e in d0.t))          # tau is variable 3 of (mu, eps, pip, tau)
        self.assertTrue(all(e[2] == 0 for e in d0.t))          # nor on pi'
        # and d0 depends on eps only through theta = eps*mu: every monomial has deg_eps <= deg_mu
        self.assertTrue(all(e[1] <= e[0] for e in d0.t))

    def test_ray_mode_closed_form_exact(self):
        """In ray variables (mu, eps, pip, tau) with lt = mu/m, eps*lt*m = eps*mu: d0 equals the product of the four
        factors written directly in mu and theta = eps*mu (exact, b1 = 1, b2 = 1/3, m^2 = 823/142944)."""
        m2 = F(823, 142944)
        mdl = MG.Model("ray", 1, F(1, 3), m2)
        b1, b2, n = mdl.b1, mdl.b2, 4
        mu, eps = GPoly.var(n, 0), GPoly.var(n, 1)
        mu2, th = mu * mu, eps * mu
        s = mu2.scale((F(0), -b1 * b2 / (6 * m2)))
        g = mu2.scale((b1 ** 2 + b2 ** 2) / (24 * m2)) - GPoly.const(n, (b1 ** 2 + b2 ** 2) / 2 + F(4, 3) * m2)
        prod = GPoly.const(n, 1)
        for s0, s12 in product((1, -1), repeat=2):
            lin = g.scale(s0) + th.scale(-(s12 * b2 + s0 * s12 * b1) / 3)
            prod = prod * (s + lin.scale(I1))
        self.assertTrue((prod - mdl.to_ray(mdl.d0_base)).is_zero())

    def test_b6_tiling_bounds_inside_detS0_zero(self):
        """Every B6 strip bound E satisfies E <= f * (smallest |eps| zero of d0 at the strip's upper mu), with the plan's
        0.01 rounding, and the zero decreases across each strip (exact at 21 rational points per strip)."""
        import json
        b1, b2, m2 = F(1), F(1, 3), F(823, 142944)

        def eps_zero(mu):
            g = ((b1 ** 2 + b2 ** 2) * (mu ** 2 / m2 - 12) - 32 * m2) / 24
            s = -b1 * b2 * mu ** 2 / (6 * m2)
            zs = [-(s + s0 * g) / (-(s12 * b2 + s0 * s12 * b1) / 3) / mu for s0, s12 in product((1, -1), repeat=2)]
            return min(abs(z) for z in zs)
        plan_path = os.path.join(os.path.dirname(HERE), "stageb", "data", "b6_tiling_plan.json")
        with open(plan_path, "rb") as f:
            plan = json.loads(f.read().decode("utf-8"))
        self.assertEqual(len(plan), 35)
        for st in plan:
            lo, hi = F(st["mu"][0]), F(st["mu"][1])
            E, frac = F(st["E"]), F(st["fraction"])
            z = eps_zero(hi)
            self.assertLessEqual(E, frac * z, st["mu"])
            self.assertLess(frac * z - E, F(1, 100), st["mu"])
            zs = [eps_zero(lo + (hi - lo) * k / 20) for k in range(21)]
            self.assertTrue(all(zs[i] >= zs[i + 1] for i in range(20)), st["mu"])
            self.assertEqual(st["leaves"][0][0], "-" + st["E"])
            self.assertEqual(st["leaves"][-1][1], st["E"])

    @unittest.skipUnless(HAVE_SYMPY, "SymPy not installed")
    def test_sympy_transcription_symbolic_b(self):
        from gen43_trackb.stageb import g5_model as GM
        g = GM.G5()
        Ig = sp.I
        s = -Ig * GM.b1 * GM.b2 * GM.lt ** 2 / 6
        gg = (GM.b1 ** 2 * GM.lt ** 2 - 12 * GM.b1 ** 2 + GM.b2 ** 2 * GM.lt ** 2 - 12 * GM.b2 ** 2 - 32 * GM.m ** 2) / 24
        c12 = -GM.b2 * GM.eps * GM.lt * GM.m / 3
        c34 = -GM.b1 * GM.eps * GM.lt * GM.m / 3
        S0 = s * sp.eye(4) + gg * GM.G[0] + c12 * GM.G[1] * GM.G[2] + c34 * GM.G[3] * GM.G[4]
        self.assertEqual(sp.expand(S0 - g.S[0]), sp.zeros(4, 4))
        prod = 1
        for s0, s12 in product((1, -1), repeat=2):
            prod *= s + Ig * (s0 * gg + s12 * c12 + s0 * s12 * c34)
        self.assertEqual(sp.expand(prod - g.d0), 0)

    @unittest.skipUnless(HAVE_SYMPY, "SymPy not installed")
    def test_sympy_published_identity_symbolic(self):
        from gen43_trackb.stageb import g5_model as GM
        a = sp.symbols("a0:4")
        b = sp.symbols("c0:4")
        eta = [-1, 1, 1, 1]
        M = sp.zeros(4, 4)
        for k in range(4):
            M += GM.G[k] * (a[k] * sp.eye(4) + GM.G[4] * b[k])
        sq = lambda v: sum(eta[k] * v[k] ** 2 for k in range(4))  # noqa: E731
        rhs = sq([a[k] + b[k] for k in range(4)]) * sq([a[k] - b[k] for k in range(4)])
        self.assertEqual(sp.expand(M.det(method="berkowitz") - rhs), 0)


# ---------------------------------------------------------------- L3
class TestL3ConstraintCount(unittest.TestCase):
    def test_L_has_rank_4_exact(self):
        """R0 = L(xi) psi: 4 independent constraint rows for nonzero rational xi (exact realified rank)."""
        from gen43_trackb.mv.gpoly import const_rank
        mdl = MG.Model("general", 1, F(1, 3))
        rng = random.Random(3011)
        for _ in range(10):
            xi = [F(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(4)]
            if not any(xi):
                continue
            v = [GPoly.const(mdl.n, x) for x in xi]
            L = mdl.L(v)
            Lc = [[(x.t.get((0,) * mdl.n, Z)) for x in row] for row in L]
            self.assertEqual(const_rank(Lc), 4, xi)

    @unittest.skipUnless(HAVE_SYMPY, "SymPy/mpmath not installed")
    def test_pip_moves_exactly_four_eigenvalues(self):
        from gen43_trackb.stageb import g5_model as GM
        with mp.workdps(40):
            self._pip_check()

    def _pip_check(self):
        from gen43_trackb.stageb import g5_model as GM
        R = sp.Rational
        tol = mp.mpf(10) ** -25
        for (mm, lt, eps, xi) in [(R(1, 7), R(2, 5), R(1, 3), [R(2, 5), R(1, 9), 1, R(-1, 4)]),
                                  (R(1, 11), R(3, 4), R(-2, 5), [1, R(1, 3), R(-1, 2), R(1, 5)])]:
            r = mp.sqrt(sum(mp.mpf(sp.Rational(x).p) ** 2 / mp.mpf(sp.Rational(x).q) ** 2 for x in xi))
            spec = {}
            for pip in (R(1, 2), R(3, 4)):
                P = GM.G5(m_=mm, lt_=lt, eps_=eps, b1_=1, b2_=R(1, 3), pip_=pip).P(xi)
                A = mp.matrix([[mp.mpmathify(sp.N(e, 50)) for e in row] for row in P.tolist()])
                spec[pip] = list(mp.eig(A, left=False, right=False))
            a, b = spec[R(1, 2)], spec[R(3, 4)]
            used, stay = set(), []
            for z in a:                       # one-to-one matching (multiplicities respected)
                j = next((j for j, w in enumerate(b) if j not in used and abs(z - w) < tol), None)
                if j is not None:
                    used.add(j)
                    stay.append(z)
            self.assertEqual(len(stay), 12)
            self.assertEqual(sum(1 for z in stay if abs(z - r) < tol), 4)      # light cone +|xi|, 4-fold
            self.assertEqual(sum(1 for z in stay if abs(z + r) < tol), 4)      # light cone -|xi|, 4-fold
            for pip, ev in ((R(1, 2), a), (R(3, 4), b)):
                pr = mp.mpf(pip.p) / pip.q * r
                self.assertEqual(sum(1 for z in ev if abs(z - pr) < tol), 2)
                self.assertEqual(sum(1 for z in ev if abs(z + pr) < tol), 2)


# ---------------------------------------------------------------- L4
def _svtool():
    if TOOLS not in sys.path:
        sys.path.insert(0, TOOLS)
    return importlib.import_module("g5_svscaling")


@unittest.skipUnless(HAVE_SVTOOL, "SymPy/mpmath or tools/g5_svscaling.py not available")
class TestL4SingularValueScaling(unittest.TestCase):
    def test_all_certified_points_agree(self):
        rows = _svtool().run()
        self.assertEqual(len(rows), 10)
        bad = [r["claim_id"] for r in rows if r["verdict"] != "AGREE"]
        self.assertEqual(bad, [])

    def test_control_planted_jordan_block(self):
        T = _svtool()
        rng = random.Random(1707)
        J = mp.matrix([[3, 1, 0, 0], [0, 3, 0, 0], [0, 0, 3, 0], [0, 0, 0, -2]])
        S = mp.matrix([[rng.randint(-3, 3) + (4 if i == j else 0) for j in range(4)] for i in range(4)])
        sl, _ = T.slopes(S * J * mp.inverse(S), mp.mpf(3))
        self.assertEqual([int(round(x)) for x in sl], [2, 1])

    def test_control_semisimple_double_root(self):
        T = _svtool()
        D = mp.diag([3, 3, 1, -2])
        S = mp.matrix([[1, 2, 0, 1], [0, 1, 3, 0], [1, 0, 1, 1], [2, 1, 0, 3]])
        sl, _ = T.slopes(S * D * mp.inverse(S), mp.mpf(3))
        self.assertEqual([int(round(x)) for x in sl], [1, 1])

    def test_control_b36_point_moved_off_crossing(self):
        """Move eps off the certified crossing: the J2 must disappear (light-cone J1 x 4 remain at lam = r)."""
        T = _svtool()
        import json
        XC = T.XC
        f = sorted(p for p in os.listdir(XC.CERTS) if p.startswith("G5-B36"))[0]
        with open(os.path.join(XC.CERTS, f), "rb") as fh:
            c = json.loads(fh.read().decode("utf-8"))
        mu, eps, tau, pip, lam = T.point(c)
        sl, _ = T.slopes(XC.P16(mu, eps * (1 + mp.mpf(10) ** -3), tau, pip), lam)
        self.assertEqual([int(round(x)) for x in sl], [1, 1, 1, 1])


# ---------------------------------------------------------------- B6-13 gap (found by the owner's 2026-11-27 run)
class TestZeroSpeedPowerRanks(unittest.TestCase):
    """The B41 handler's rank sequence of A^k on planted Jordan matrices over Q(theta), theta = sqrt(2).
    At every real zero-speed point rank A = rank A^2, so starting the sequence at A^2 (planted bug B6-13) changes
    nothing there; these matrices make the difference visible."""

    def setUp(self):
        from gen43_trackb.mv.aeval import AEval
        from gen43_trackb.mv.g5_claims_b5 import _CM
        self.cm = _CM(AEval([-2, 0, 1], 1, 2))

    @staticmethod
    def mat(rows):
        from gen43_trackb.mv import poly as UP
        return [[(UP.norm(re), UP.norm(im)) for re, im in row] for row in rows]

    def ranks(self, rows):
        from gen43_trackb.mv.g5_claims_b6 import _power_ranks
        return _power_ranks(self.cm, self.mat(rows), len(rows))

    def test_jordan_block_at_zero(self):
        z, one, th, ith = ([], []), ([1], []), ([0, 1], []), ([], [0, 1])
        A = [[z, one, z, z], [z, z, z, z], [z, z, th, ith], [z, z, z, one]]     # J2(0) + invertible 2x2
        self.assertEqual(self.ranks(A), [4, 3, 2, 2])

    def test_jordan_block_of_size_three(self):
        z, th = ([], []), ([0, 1], [])
        A = [[z, th, z], [z, z, th], [z, z, z]]                                # theta * J3(0)
        self.assertEqual(self.ranks(A), [3, 2, 1, 0, 0])

    def test_semisimple_zero(self):
        z = ([], [])
        A = [[z, z, z], [z, z, z], [z, z, ([1, 1], [0, 1])]]
        self.assertEqual(self.ranks(A), [3, 1, 1])

    def test_jordan_block_with_imaginary_entry(self):
        z, th, i1 = ([], []), ([0, 1], []), ([], [1])
        B = [[z, i1, z], [z, z, z], [z, z, th]]                                # i * J2(0) + theta
        self.assertEqual(self.ranks(B), [3, 2, 1, 1])


# ---------------------------------------------------------------- L5
def mp_from(n, d):
    return MPoly(n, {tuple(e): F(c) for e, c in d.items()})


class TestL5BernsteinCertification(unittest.TestCase):
    UNIT2 = [Iv(F(0), F(1)), Iv(F(0), F(1))]

    def test_soundness_root_inside_never_proven(self):
        # p = (x - 1/3)^2 + (y - 2/7)^2  has the root (1/3, 2/7) inside (never a dyadic corner/midpoint)
        p = mp_from(2, {(2, 0): 1, (1, 0): F(-2, 3), (0, 0): F(1, 9) + F(4, 49), (0, 2): 1, (0, 1): F(-4, 7)})
        for depth in (0, 4, 8):
            st, _ = BX.prove_nonneg(p, self.UNIT2, strict=True, max_depth=depth)
            self.assertNotEqual(st, "PROVEN", depth)
        st, _ = BX.prove_nonneg(p, self.UNIT2, strict=False, max_depth=6)   # nonneg version is true but tight
        self.assertIn(st, ("PROVEN", "UNPROVEN"))

    def test_soundness_sign_change_random(self):
        rng = random.Random(20701)
        for _ in range(15):
            r = (F(rng.randint(1, 20), 21), F(rng.randint(1, 20), 23))
            c = F(rng.randint(1, 5))
            # p = c (x - r0) (y + 1) has a sign change inside the box
            p = mp_from(2, {(1, 1): c, (1, 0): c, (0, 1): -c * r[0], (0, 0): -c * r[0]})
            st, _ = BX.prove_nonneg(p, self.UNIT2, max_depth=5)
            self.assertNotEqual(st, "PROVEN")

    def test_soundness_interior_dip_not_at_corners(self):
        """p = (x-1/3)^2 + (y-2/7)^2 - 10^-6 is negative only in a tiny disc away from every corner and midpoint of the
        first levels; it must never be PROVEN (strict or not), at any depth."""
        p = mp_from(2, {(2, 0): 1, (1, 0): F(-2, 3), (0, 0): F(1, 9) + F(4, 49) - F(1, 10 ** 6), (0, 2): 1,
                        (0, 1): F(-4, 7)})
        for strict in (False, True):
            for depth in (0, 3, 6, 10):
                st, _ = BX.prove_nonneg(p, self.UNIT2, strict=strict, max_depth=depth)
                self.assertNotEqual(st, "PROVEN", (strict, depth))

    def test_strict_requires_positive_minimum_coefficient(self):
        """Specification pin: p = 1 - 2x + 2x^2 > 0 on [0,1] but its middle Bernstein coefficient is exactly 0, so a strict
        proof at depth 0 must be UNPROVEN, and one bisection makes it PROVEN. (Weakening 'min > 0' to 'min >= 0' cannot
        make a false strict claim pass -- the corner pre-check catches every zero with all coefficients >= 0 -- but it
        would change this documented behaviour.)"""
        p = mp_from(1, {(0,): 1, (1,): -2, (2,): 2})
        box = [Iv(F(0), F(1))]
        cb, _ = bernstein_coeffs(p, box)
        self.assertEqual(sorted(cb.values()), [0, 1, 1])
        self.assertEqual(BX.prove_nonneg(p, box, strict=True, max_depth=0)[0], "UNPROVEN")
        self.assertEqual(BX.prove_nonneg(p, box, strict=True, max_depth=1)[0], "PROVEN")
        self.assertEqual(BX.prove_nonneg(p, box, strict=False, max_depth=0)[0], "PROVEN")

    def test_completeness_strictly_positive(self):
        for eps in (F(1, 10), F(1, 1000)):
            p = mp_from(2, {(2, 0): 1, (1, 0): F(-2, 3), (0, 0): F(1, 9) + F(4, 49) + eps, (0, 2): 1,
                            (0, 1): F(-4, 7)})
            st, info = BX.prove_nonneg(p, self.UNIT2, strict=True, max_depth=14)
            self.assertEqual(st, "PROVEN", (eps, info))

    def test_subdivision_tightens_enclosure(self):
        rng = random.Random(1993)
        for _ in range(10):
            terms = {(i, j): F(rng.randint(-6, 6), rng.randint(1, 5)) for i in range(3) for j in range(3)}
            p = mp_from(2, terms)
            box = [Iv(F(-1), F(2)), Iv(F(0), F(1))]
            cb, _ = bernstein_coeffs(p, box)
            lo, hi = min(cb.values()), max(cb.values())
            for child in BX._bisect(box):
                cc, _ = bernstein_coeffs(p, child)
                self.assertGreaterEqual(min(cc.values()), lo)
                self.assertLessEqual(max(cc.values()), hi)

    def test_corner_coefficients_are_exact_values(self):
        rng = random.Random(40)
        terms = {(i, j): F(rng.randint(-6, 6), rng.randint(1, 5)) for i in range(4) for j in range(3)}
        p = mp_from(2, terms)
        box = [Iv(F(1, 3), F(5, 4)), Iv(F(-2, 7), F(1, 2))]
        cb, degs = bernstein_coeffs(p, box)
        for i in (0, degs[0]):
            for j in (0, degs[1]):
                pt = [box[0].lo if i == 0 else box[0].hi, box[1].lo if j == 0 else box[1].hi]
                self.assertEqual(cb[(i, j)], p.ev(pt))


if __name__ == "__main__":
    unittest.main()

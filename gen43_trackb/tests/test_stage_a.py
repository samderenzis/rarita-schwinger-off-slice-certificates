"""Stage A unit and property tests (deterministic seeds; stdlib only).

Each property compares an M-V routine against an independent computation.
Run from the folder that contains gen43_trackb/:   python -m unittest discover -s gen43_trackb/tests -v
"""
import random
import unittest
from fractions import Fraction as Fr
from math import isqrt

from gen43_trackb import canon
from gen43_trackb.mv import poly as P
from gen43_trackb.mv import qsqrt as QS
from gen43_trackb.mv.aeval import AEval
from gen43_trackb.mv.boxcheck import prove_nonneg
from gen43_trackb.mv.interval import Iv
from gen43_trackb.mv.irreducible import ddf_degrees
from gen43_trackb.mv.linalg import det_bareiss, det_q, rank_q
from gen43_trackb.mv.mpoly import MPoly, bernstein_coeffs

SEED = 20261126


def rfrac(rng, k=9, den=7):
    return Fr(rng.randint(-k, k), rng.randint(1, den))


class TestPoly(unittest.TestCase):
    def test_divmod_identity(self):
        rng = random.Random(SEED)
        for _ in range(300):
            a = P.norm([rfrac(rng) for _ in range(rng.randint(0, 7))])
            b = P.norm([rfrac(rng) for _ in range(rng.randint(1, 5))])
            if not b:
                continue
            q, r = P.divmod_(a, b)
            self.assertEqual(P.add(P.mul(q, b), r), a)
            self.assertLess(P.deg(r), P.deg(b))

    def test_xgcd_bezout(self):
        rng = random.Random(SEED + 1)
        for _ in range(200):
            a = P.norm([rfrac(rng) for _ in range(rng.randint(1, 6))])
            b = P.norm([rfrac(rng) for _ in range(rng.randint(1, 6))])
            if not a or not b:
                continue
            g, s, t = P.xgcd(a, b)
            self.assertEqual(P.add(P.mul(s, a), P.mul(t, b)), g)
            self.assertEqual(P.rem(a, g), P.ZERO)
            self.assertEqual(P.rem(b, g), P.ZERO)

    def test_sturm_vs_known_roots(self):
        """Square-free product of (x - r_i) with known rational roots: Sturm count equals
        the number of r_i strictly inside (a, b)."""
        rng = random.Random(SEED + 2)
        for _ in range(300):
            roots = sorted({Fr(rng.randint(-20, 20), rng.randint(1, 4)) for _ in range(rng.randint(1, 6))})
            p = P.ONE
            for r in roots:
                p = P.mul(p, (-r, Fr(1)))
            a, b = sorted([Fr(rng.randint(-60, 60), 7), Fr(rng.randint(-60, 60), 7)])
            if a == b or P.ev(p, a) == 0 or P.ev(p, b) == 0:
                continue
            self.assertEqual(P.count_roots_open(p, a, b), sum(1 for r in roots if a < r < b))


class TestInterval(unittest.TestCase):
    def test_ops_contain_point_results(self):
        rng = random.Random(SEED + 3)
        for _ in range(500):
            x1, x2 = sorted([rfrac(rng), rfrac(rng)])
            y1, y2 = sorted([rfrac(rng), rfrac(rng)])
            X, Y = Iv(x1, x2), Iv(y1, y2)
            x = x1 + (x2 - x1) * Fr(rng.randint(0, 10), 10)
            y = y1 + (y2 - y1) * Fr(rng.randint(0, 10), 10)
            self.assertTrue((X + Y).contains(x + y))
            self.assertTrue((X - Y).contains(x - y))
            self.assertTrue((X * Y).contains(x * y))
            k = rng.randint(0, 5)
            self.assertTrue((X ** k).contains(x ** k))


class TestBernstein(unittest.TestCase):
    def test_enclosure_contains_exact_samples(self):
        rng = random.Random(SEED + 4)
        for _ in range(120):
            n = rng.randint(1, 2)
            terms = {}
            for _ in range(rng.randint(1, 5)):
                e = tuple(rng.randint(0, 3) for _ in range(n))
                terms[e] = terms.get(e, 0) + rfrac(rng)
            p = MPoly(n, terms)
            box = []
            for _ in range(n):
                a, b = sorted([rfrac(rng), rfrac(rng)])
                if a == b:
                    b = a + 1
                box.append(Iv(a, b))
            coeffs, _ = bernstein_coeffs(p, box)
            lo, hi = min(coeffs.values()), max(coeffs.values())
            for _ in range(15):
                pt = [iv.lo + iv.width() * Fr(rng.randint(0, 12), 12) for iv in box]
                v = p.ev(pt)
                self.assertTrue(lo <= v <= hi, (p.t, box, pt))

    def test_prove_nonneg_never_certifies_false_claim(self):
        """Polynomials with a known negative value somewhere: never PROVEN."""
        rng = random.Random(SEED + 5)
        for _ in range(60):
            c = Fr(rng.randint(1, 20), 100)
            p = MPoly(1, {(2,): 1, (0,): -c})  # x^2 - c < 0 near 0
            r, _ = prove_nonneg(p, [Iv(-1, 1)], max_depth=6)
            self.assertNotEqual(r, "PROVEN")


class TestAlgebraic(unittest.TestCase):
    def test_aeval_sign_matches_qsqrt_sign(self):
        """Two independent sign procedures: AEVAL (Sturm refinement) vs QSQRT closed form."""
        rng = random.Random(SEED + 6)
        for d in (2, 3, 5, 6, 7, 10):
            for _ in range(40):
                a, b = rfrac(rng, 30, 5), rfrac(rng, 30, 5)
                ae = AEval((Fr(-d), Fr(0), Fr(1)), isqrt(d), isqrt(d) + 1)
                self.assertEqual(ae.sign(P.norm([a, b])), QS.sign(a, b, d))

    def test_aeval_zero_on_reducible(self):
        # p = (x^2 - 2)(x - 3), theta = 3 isolated in (5/2, 7/2)
        p = P.mul((Fr(-2), Fr(0), Fr(1)), (Fr(-3), Fr(1)))
        ae = AEval(p, Fr(5, 2), Fr(7, 2))
        self.assertTrue(ae.is_zero((Fr(-3), Fr(1))))
        self.assertFalse(ae.is_zero((Fr(-2), Fr(0), Fr(1))))
        inv = ae.inverse((Fr(-2), Fr(0), Fr(1)))  # 1/(9-2) = 1/7
        self.assertEqual(ae.sign(P.sub(inv, (Fr(1, 7),))), 0)

    def test_qsqrt_normalize_roundtrip(self):
        rng = random.Random(SEED + 7)
        for _ in range(300):
            rho = Fr(rng.randint(1, 500), rng.randint(1, 500))
            res = QS.normalize(rho)
            if res[0] == "QQ":
                self.assertEqual(res[1] ** 2, rho)
            else:
                _, d, f = res
                self.assertGreater(d, 1)
                self.assertEqual(f * f * d, rho)
                self.assertTrue(f > 0)


class TestLinalgAndFields(unittest.TestCase):
    def test_bareiss_matches_numeric_det(self):
        rng = random.Random(SEED + 8)
        for _ in range(40):
            n = rng.randint(1, 4)
            M = [[MPoly(2, {(rng.randint(0, 1), rng.randint(0, 1)): rfrac(rng), (0, 0): rfrac(rng)}) for _ in range(n)] for _ in range(n)]
            d = det_bareiss(M)
            for _ in range(5):
                pt = [rfrac(rng), rfrac(rng)]
                self.assertEqual(d.ev(pt), det_q([[e.ev(pt) for e in row] for row in M]))

    def test_rank_q_matches_construction(self):
        rng = random.Random(SEED + 9)
        for _ in range(60):
            r = rng.randint(0, 4)
            A = [[rfrac(rng) for _ in range(r)] for _ in range(5)]
            B = [[rfrac(rng) for _ in range(5)] for _ in range(r)]
            M = [[sum((A[i][k] * B[k][j] for k in range(r)), Fr(0)) for j in range(5)] for i in range(5)]
            self.assertLessEqual(rank_q(M), r)

    def test_ddf_on_known_products(self):
        # over F_7: (x^2 + 1)(x + 3)(x^3 + x + 1)?  x^2+1 irreducible mod 7 (7 = 3 mod 4);
        # x^3 + x + 1 mod 7: check it has no root, so irreducible (degree 3)
        p = 7
        cubic = [1, 1, 0, 1]
        self.assertTrue(all((x ** 3 + x + 1) % p for x in range(p)))
        f = [1]
        for g in ([1, 0, 1], [3, 1], cubic):
            r = [0] * (len(f) + len(g) - 1)
            for i, a in enumerate(f):
                for j, b in enumerate(g):
                    r[i + j] = (r[i + j] + a * b) % p
            f = r
        self.assertEqual(sorted(ddf_degrees(f, p)), [1, 2, 3])


class TestCanon(unittest.TestCase):
    def test_float_rejected_and_lf(self):
        with self.assertRaises(canon.CanonError):
            canon.dumps({"x": 0.5})
        self.assertNotIn("\r", canon.dumps({"a": ["1/2", 3]}))


if __name__ == "__main__":
    unittest.main()


# ===================== Revision R1 regression tests =====================
import copy
import os
import tempfile

from gen43_trackb import fixtures as FXR
from gen43_trackb import m0_provenance as M0R
from gen43_trackb.mv import aeval as AEM
from gen43_trackb.mv import verifier as MVR


def _mk_ident(cid, l, r):
    return FXR._ident(cid, l, r)


class TestR1Finding1(unittest.TestCase):
    def test_random_claim_lists_never_certify_unless_valid(self):
        rng = random.Random(SEED + 101)
        base = {f["certificate"]["claim_id"]: f["certificate"] for f in FXR.build()}["C7-no-root-box"]
        vocab = ["K-Y", "K-EX", "K-UN", "K-RG", "", "UNKNOWN", "k-ex", "K-EX ", None, 1]
        for _ in range(300):
            cl = [rng.choice(vocab) for _ in range(rng.randint(0, 5))]
            c = copy.deepcopy(base)
            c["objects"]["claims"] = cl
            r = MVR.verify_one(c)
            valid = bool(cl) and all(isinstance(k, str) and k in MVR.KRAWCZYK_VOCAB for k in cl) and len(set(cl)) == len(cl)
            if not valid:
                self.assertEqual(r["verdict"], "ERROR", cl)
            else:
                # no-root box: K-EX can never be CERTIFIED; others are
                self.assertEqual(r["verdict"] == "CERTIFIED", "K-EX" not in cl, cl)


class TestR1Finding2(unittest.TestCase):
    def test_duplicate_ids_never_substitute_results(self):
        rng = random.Random(SEED + 102)
        for _ in range(200):
            k = rng.randint(2, 6)
            certs = []
            for i in range(k):
                true = rng.random() < 0.5
                cid = rng.choice(["DUP", "dup", f"U{i}"])
                certs.append(_mk_ident(cid, "1", "1" if true else "0"))
            b = MVR.verify_batch(certs)
            folded = [c["claim_id"].casefold() for c in certs]
            for c, r in zip(certs, b["results"]):
                self.assertEqual(r["certificate_sha256"], canon.sha256_bytes(canon.to_bytes(c)))
                false_claim = c["objects"]["rhs"]["terms"][0][1] == "0"
                if false_claim:
                    self.assertNotEqual(r["verdict"], "CERTIFIED")
                if folded.count(c["claim_id"].casefold()) > 1:
                    self.assertEqual(r["verdict"], "ERROR")
            if len(set(folded)) < len(folded):
                self.assertEqual(b["batch_structure_status"], "FAIL")

    def test_random_dependency_graphs_respect_closure(self):
        """CERTIFIED only if every claim reachable via depends_on is a true identity and no cycle."""
        rng = random.Random(SEED + 103)
        for _ in range(200):
            n = rng.randint(1, 6)
            truth = [rng.random() < 0.7 for _ in range(n)]
            deps = [[f"N{j}" for j in range(n) if rng.random() < 0.3] for _ in range(n)]
            certs = []
            for i in range(n):
                c = _mk_ident(f"N{i}", "1", "1" if truth[i] else "0")
                c["depends_on"] = deps[i]
                certs.append(c)
            res = MVR.verify_batch(certs)["results"]
            graph = {i: [int(d[1:]) for d in deps[i]] for i in range(n)}

            def closure(i):
                seen, st = set(), [i]
                while st:
                    v = st.pop()
                    for w in graph[v]:
                        if w not in seen:
                            seen.add(w)
                            st.append(w)
                return seen
            for i in range(n):
                cl = closure(i)
                ok = truth[i] and i not in cl and all(truth[j] and j not in closure(j) for j in cl)
                self.assertEqual(res[i]["verdict"] == "CERTIFIED", ok, (i, truth, deps))


class TestR1M0(unittest.TestCase):
    def test_symlink_escaping_bundle_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            outside = os.path.join(tmp, "outside.txt")
            with open(outside, "wb") as f:
                f.write(b"secret\n")
            bundle = os.path.join(tmp, "bundle")
            os.makedirs(bundle)
            link = os.path.join(bundle, "link.txt")
            try:
                os.symlink(outside, link)
            except (OSError, NotImplementedError, AttributeError):
                self.skipTest("symlinks unavailable on this system (e.g. Windows without privilege)")
            text = f"{canon.sha256_bytes(b'secret' + bytes([10]))}  link.txt\n".encode()
            with open(os.path.join(bundle, "SHA256SUMS"), "wb") as f:
                f.write(text)
            rec = M0R.authenticate(bundle, anchor_digest=canon.sha256_bytes(text))
            self.assertEqual(rec["status"], "FAIL")
            self.assertEqual(rec["files"][0]["status"], "ESCAPES_BUNDLE")

    def test_anchor_on_other_drive_does_not_crash(self):
        self.assertFalse(M0R._inside(os.path.abspath(__file__), tempfile.gettempdir() + os.sep + "nonexistent-root"))


class TestR1AEval(unittest.TestCase):
    def test_refinement_exhaustion_is_error_not_certified(self):
        old = AEM.AEval.MAX_BISECT
        try:
            AEM.AEval.MAX_BISECT = 3
            c = {f["certificate"]["claim_id"]: f["certificate"] for f in FXR.build()}["C2-sqrt2-near-decimal-neg"]
            r = MVR.verify_one(c)
            self.assertEqual(r["verdict"], "ERROR")
        finally:
            AEM.AEval.MAX_BISECT = old

    def test_unexpected_exception_is_error(self):
        orig = MVR.HANDLERS["poly_identity"]
        try:
            MVR.HANDLERS["poly_identity"] = lambda c, rep: (_ for _ in ()).throw(RuntimeError("boom"))
            r = MVR.verify_one(_mk_ident("X", "1", "1"))
            self.assertEqual(r["verdict"], "ERROR")
        finally:
            MVR.HANDLERS["poly_identity"] = orig


# ===================== Revision R2 regression tests =====================
class TestR2Vacuity(unittest.TestCase):
    EVIDENCE_LISTS = [  # (fixture id, path to an evidence-bearing list)
        ("C3-primitive-sqrt2-sqrt3", ("objects", "generators")),
        ("X-tiling-ok", ("objects", "leaves")),
        ("X-identity-ok", ("objects", "rhs_product")),
        ("X-minor-positive-on-box", ("objects", "rows")),
        ("X-minor-positive-on-box", ("objects", "cols")),
        ("C7-circle-line-2d", ("objects", "F")),
        ("C7-circle-line-2d", ("objects", "Y")),
        ("C4-reducible-rank2", ("objects", "matrix")),
        ("C6-correct-enclosure", ("enclosures",)),
        ("X-inverse-norm", ("objects", "B")),
        ("X-inverse-norm", ("objects", "R")),
    ]

    def test_emptied_evidence_never_certifies(self):
        fx = {f["certificate"]["claim_id"]: f["certificate"] for f in FXR.build()}
        for cid, path in self.EVIDENCE_LISTS:
            for empty in ([], None, {}):
                c = copy.deepcopy(fx[cid])
                tgt = c
                for k in path[:-1]:
                    tgt = tgt[k]
                tgt[path[-1]] = empty
                r = MVR.verify_one(c)
                self.assertNotEqual(r["verdict"], "CERTIFIED", (cid, path, empty))

    def test_empty_batch_is_structural_failure(self):
        b = MVR.verify_batch([])
        self.assertEqual(b["batch_structure_status"], "FAIL")
        self.assertFalse(b["all_claims_certified"])

    def test_structure_pass_does_not_mean_certified(self):
        b = MVR.verify_batch([_mk_ident("T", "1", "1"), _mk_ident("F", "0", "1")])
        self.assertEqual(b["batch_structure_status"], "PASS")
        self.assertFalse(b["all_claims_certified"])
        self.assertEqual(b["mathematical_summary"], {"CERTIFIED": 1, "REFUTED": 1})


class TestR2M0Race(unittest.TestCase):
    def _bundle(self, tmp, content):
        b = os.path.join(tmp, "b")
        os.makedirs(b)
        with open(os.path.join(b, "a.txt"), "wb") as f:
            f.write(content)
        m = f"{canon.sha256_bytes(content)}  a.txt\n".encode()
        with open(os.path.join(b, "SHA256SUMS"), "wb") as f:
            f.write(m)
        return b, canon.sha256_bytes(m)

    def test_manifest_swap_after_read_cannot_inject_entries(self):
        with tempfile.TemporaryDirectory() as tmp:
            b, anchor = self._bundle(tmp, b"good\n")
            evil = b"evil\n"

            def hook(event, path):
                if event == "manifest_read":
                    with open(os.path.join(b, "a.txt"), "wb") as f:
                        f.write(evil)
                    with open(path, "wb") as f:
                        f.write(f"{canon.sha256_bytes(evil)}  a.txt\n".encode())
            M0R._HOOK = hook
            try:
                rec, inputs = M0R.authenticate(b, anchor_digest=anchor, return_inputs=True)
            finally:
                M0R._HOOK = None
            self.assertEqual(rec["status"], "FAIL")
            self.assertEqual(inputs, {})
            self.assertNotIn(canon.sha256_bytes(evil), [f.get("expected") for f in rec["files"]])

    def test_input_atomically_replaced_during_read_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            b, anchor = self._bundle(tmp, b"good\n")
            st = os.stat(os.path.join(b, "a.txt"))
            if st.st_ino == 0:
                self.skipTest("filesystem does not report file identities")

            def hook(event, path):
                if event == "input_read":
                    tmpf = path + ".new"
                    with open(tmpf, "wb") as f:
                        f.write(b"good\n")  # same bytes, different file: still must be detected
                    os.replace(tmpf, path)
            M0R._HOOK = hook
            try:
                rec = M0R.authenticate(b, anchor_digest=anchor)
            finally:
                M0R._HOOK = None
            self.assertEqual(rec["status"], "FAIL")
            self.assertEqual(rec["files"][0]["status"], "CHANGED_DURING_READ")

    def test_verified_bytes_are_the_hashed_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            b, anchor = self._bundle(tmp, b"payload\n")
            rec, inputs = M0R.authenticate(b, anchor_digest=anchor, return_inputs=True)
            self.assertEqual(rec["status"], "PASS")
            self.assertEqual(canon.sha256_bytes(inputs["a.txt"]), rec["files"][0]["computed"])


# ===================== Revision R3 regression tests =====================
class TestR3ManifestLocation(unittest.TestCase):
    def test_symlinked_manifest_outside_bundle_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            b = os.path.join(tmp, "b")
            os.makedirs(b)
            data = b"input\n"
            with open(os.path.join(b, "a.txt"), "wb") as f:
                f.write(data)
            man = f"{canon.sha256_bytes(data)}  a.txt\n".encode()
            ext = os.path.join(tmp, "ext.sums")
            with open(ext, "wb") as f:
                f.write(man)
            try:
                os.symlink(ext, os.path.join(b, "SHA256SUMS"))
            except (OSError, NotImplementedError, AttributeError):
                self.skipTest("symlinks unavailable on this system")
            rec = M0R.authenticate(b, anchor_digest=canon.sha256_bytes(man))
            self.assertEqual(rec["status"], "FAIL")
            self.assertIn("outside the bundle", rec["reason"])

    def test_manifest_still_read_once_with_race_hook(self):
        with tempfile.TemporaryDirectory() as tmp:
            b = os.path.join(tmp, "b")
            os.makedirs(b)
            with open(os.path.join(b, "a.txt"), "wb") as f:
                f.write(b"good\n")
            man = f"{canon.sha256_bytes(b'good' + bytes([10]))}  a.txt\n".encode()
            with open(os.path.join(b, "SHA256SUMS"), "wb") as f:
                f.write(man)
            events = []
            M0R._HOOK = lambda e, p: events.append(e)
            try:
                rec = M0R.authenticate(b, anchor_digest=canon.sha256_bytes(man))
            finally:
                M0R._HOOK = None
            self.assertEqual(rec["status"], "PASS")
            self.assertEqual(events.count("manifest_read"), 1)

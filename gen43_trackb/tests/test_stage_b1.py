"""Stage B, first commit (B1): fullmatch fix, input_hashes binding, consumer rules, bundle M0.

All fixtures here are synthetic.  The real-bundle run is done by tools/stage_b_run.py.
"""
import copy
import hashlib
import io
import os
import tempfile
import unittest
import zipfile

from gen43_trackb import m0_provenance as M0
from gen43_trackb.mv import verifier as MV
from gen43_trackb.stageb import bundle_m0 as BM

ONE = {"nvars": 1, "terms": [[[0], "1"]]}


def ident(cid, system="synthetic", ih=None, **kw):
    c = {"schema_version": "gen43-cert/1", "claim_id": cid, "claim_type": "poly_identity", "system": system,
         "variables": ["x"], "coefficient_representation": {"type": "QQ"},
         "objects": {"lhs": ONE, "rhs": ONE}, "depends_on": [], "input_hashes": ih or {},
         "generator": "test"}
    c.update(kw)
    return c


H = "a" * 64
REC = {"bundle/a.py": H}


class FullmatchTest(unittest.TestCase):
    def test_trailing_newline_manifest_name_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "SHA256SUMS"), "wb") as f:
                f.write(b"")
            r = M0.authenticate(d, manifest_name="SHA256SUMS\n", anchor_digest=hashlib.sha256(b"").hexdigest())
            self.assertEqual(r["status"], "FAIL")
            self.assertIn("plain file name", r["reason"])

    def test_trailing_newline_anchor_after_strip_still_ok_but_inner_newline_rejected(self):
        self.assertIsNone(M0.HEX64.fullmatch("a" * 64 + "\n"))
        self.assertIsNotNone(M0.HEX64.fullmatch("a" * 64))


class BindingTest(unittest.TestCase):
    def test_synthetic_without_record_not_verified(self):
        r = MV.verify_one(ident("s1", ih={"bundle/a.py": H}))
        self.assertEqual(r["verdict"], "CERTIFIED")
        self.assertTrue(r["input_hashes_status"].startswith("NOT VERIFIED"))

    def test_verified_against_record(self):
        r = MV.verify_one(ident("s2", system="G-5", ih={"bundle/a.py": H}), REC)
        self.assertEqual(r["verdict"], "CERTIFIED")
        self.assertEqual(r["input_hashes_status"], "VERIFIED against M0 record")

    def test_digest_mismatch_is_error(self):
        r = MV.verify_one(ident("s3", system="G-5", ih={"bundle/a.py": "b" * 64}), REC)
        self.assertEqual((r["verdict"], r["input_hashes_status"]), ("ERROR", "MISMATCH"))

    def test_unknown_name_is_error(self):
        r = MV.verify_one(ident("s4", system="G-5", ih={"bundle/zzz.py": H}), REC)
        self.assertEqual((r["verdict"], r["input_hashes_status"]), ("ERROR", "MISMATCH"))

    def test_g5_without_record_not_certified(self):
        r = MV.verify_one(ident("s5", system="G-5", ih={"bundle/a.py": H}))
        self.assertEqual(r["verdict"], "INCONCLUSIVE")

    def test_g5_without_input_hashes_not_certified(self):
        r = MV.verify_one(ident("s6", system="G-5"), REC)
        self.assertEqual(r["verdict"], "INCONCLUSIVE")

    def test_binding_never_upgrades(self):
        c = ident("s7", system="G-5", ih={"bundle/a.py": H})
        c["objects"]["rhs"] = {"nvars": 1, "terms": [[[0], "2"]]}
        self.assertEqual(MV.verify_one(c, REC)["verdict"], "REFUTED")

    def test_bad_record_rejected(self):
        for bad in ({}, {"a": "xyz"}, [1], {"": H}):
            self.assertEqual(MV.verify_one(ident("s8"), bad)["verdict"], "ERROR")

    def test_batch_passes_record(self):
        out = MV.verify_batch([ident("s9", system="G-5", ih={"bundle/a.py": H})], REC)
        self.assertTrue(out["all_claims_certified"])


def krawczyk_cert(cid, claims=None):
    # F(x) = x^2 - 2 on [1.3, 1.5]: Stage A toy system (known to certify all four sub-claims)
    o = {"F": [{"nvars": 1, "terms": [[[2], "1"], [[0], "-2"]]}], "unknowns": 1, "X": [["13/10", "3/2"]],
         "x_tilde": ["7/5"], "Y": [["5/14"]]}
    if claims is not None:
        o["claims"] = claims
    return {"schema_version": "gen43-cert/1", "claim_id": cid, "claim_type": "krawczyk", "system": "synthetic",
            "variables": ["x"], "coefficient_representation": {"type": "QQ"}, "objects": o,
            "domain": [["13/10", "3/2"]], "depends_on": [], "input_hashes": {}, "generator": "test"}


class ConsumerRuleTest(unittest.TestCase):
    def consumer(self, uses):
        c = ident("use", depends_on=["k"], domain=[["7/5", "7/5"]])
        c["variables"] = ["x"]
        if uses is not None:
            c["dependency_uses"] = uses
        return c

    def run_pair(self, kclaims, uses):
        out = MV.verify_batch([krawczyk_cert("k", kclaims), self.consumer(uses)])
        self.assertEqual(out["results"][0]["verdict"], "CERTIFIED", out["results"][0]["reason"])
        return out["results"][1]

    def test_unstated_use_not_certified(self):
        self.assertEqual(self.run_pair(None, None)["verdict"], "INCONCLUSIVE")

    def test_existence_needs_ky_kex(self):
        self.assertEqual(self.run_pair(["K-Y", "K-EX"], {"k": {"krawczyk": "existence"}})["verdict"], "CERTIFIED")
        self.assertEqual(self.run_pair(["K-Y", "K-UN"], {"k": {"krawczyk": "existence"}})["verdict"], "INCONCLUSIVE")

    def test_uniqueness_needs_kun(self):
        self.assertEqual(self.run_pair(["K-Y", "K-EX"], {"k": {"krawczyk": "uniqueness"}})["verdict"], "INCONCLUSIVE")
        self.assertEqual(self.run_pair(["K-Y", "K-EX", "K-UN"], {"k": {"krawczyk": "uniqueness"}})["verdict"], "CERTIFIED")

    def test_regularity_needs_krg(self):
        self.assertEqual(self.run_pair(["K-Y", "K-EX", "K-UN"], {"k": {"krawczyk": "regularity"}})["verdict"], "INCONCLUSIVE")
        self.assertEqual(self.run_pair(None, {"k": {"krawczyk": "regularity"}})["verdict"], "CERTIFIED")

    def test_bad_use_value_is_error(self):
        self.assertEqual(self.run_pair(None, {"k": {"krawczyk": "everything"}})["verdict"], "ERROR")


def zip_bytes(files):
    """Zip with member names stored EXACTLY as given. zipfile would turn "\\" into "/" on Windows;
    setting ZipInfo.filename after construction keeps the raw name on every platform (B6.1)."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for n, b in files.items():
            zi = zipfile.ZipInfo(n, date_time=(2026, 1, 1, 0, 0, 0))
            zi.filename = n
            zi.external_attr = 0o600 << 16
            z.writestr(zi, b)
    return buf.getvalue()


def good_bundle(extra=None):
    files = {BM.TOP + "/a.py": b"x = 1\n", BM.TOP + "/b.md": b"# b\n"}
    lines = "".join(f"{hashlib.sha256(b).hexdigest()}  {n}\n" for n, b in sorted(files.items()))
    files[BM.MANIFEST_MEMBER] = lines.encode()
    files.update(extra or {})
    return files


class BundleM0Test(unittest.TestCase):
    def go(self, files, digest=None):
        with tempfile.TemporaryDirectory() as d:
            zp = os.path.join(d, "b.zip")
            zb = zip_bytes(files)
            with open(zp, "wb") as f:
                f.write(zb)
            return BM.stage(zp, digest or hashlib.sha256(zb).hexdigest(), os.path.join(d, "stage"))

    def test_good(self):
        rec, inp = self.go(good_bundle())
        self.assertEqual(rec["status"], "PASS", rec["reason"])
        self.assertEqual(set(inp), {BM.TOP + "/a.py", BM.TOP + "/b.md"})

    def test_wrong_owner_digest(self):
        rec, inp = self.go(good_bundle(), "0" * 64)
        self.assertEqual((rec["status"], rec["zip_check"], inp), ("FAIL", "FAIL", {}))
        self.assertIsNone(rec["derived_anchor"])

    def test_malformed_owner_digest(self):
        rec, _ = self.go(good_bundle(), "xyz")
        self.assertEqual(rec["status"], "FAIL")

    def test_consistent_replacement_inside_zip_detected_by_owner_digest(self):
        # file and manifest entry replaced consistently; only the owner's zip digest catches it
        good = good_bundle()
        owner = hashlib.sha256(zip_bytes(good)).hexdigest()
        files = {BM.TOP + "/a.py": b"x = 2\n", BM.TOP + "/b.md": b"# b\n"}
        lines = "".join(f"{hashlib.sha256(b).hexdigest()}  {n}\n" for n, b in sorted(files.items()))
        files[BM.MANIFEST_MEMBER] = lines.encode()
        rec, inp = self.go(files, owner)
        self.assertEqual((rec["status"], inp), ("FAIL", {}))

    def test_tampered_file(self):
        files = good_bundle()
        files[BM.TOP + "/a.py"] = b"x = 3\n"
        rec, inp = self.go(files)
        self.assertEqual((rec["status"], inp), ("FAIL", {}))

    def test_traversal_member(self):
        rec, _ = self.go(good_bundle({BM.TOP + "/../evil.py": b""}))
        self.assertEqual((rec["status"], rec["member_check"]), ("FAIL", "FAIL"))

    def test_member_outside_top(self):
        rec, _ = self.go(good_bundle({"other/x.py": b""}))
        self.assertEqual(rec["member_check"], "FAIL")

    def test_backslash_member(self):
        rec, _ = self.go(good_bundle({BM.TOP + "\\x.py": b""}))
        self.assertEqual(rec["member_check"], "FAIL")

    def test_raw_name_checked(self):
        """B6.1: on Windows zipfile normalizes "\\" to "/" in filename; the raw orig_filename must be checked too.
        Simulated on every platform: a member whose normalized name is safe but whose raw name has a backslash."""
        import types
        real = zipfile.ZipFile.infolist

        def fake_infolist(zself):
            out = []
            for i in real(zself):
                if i.filename == BM.TOP + "/a.py":
                    i.orig_filename = BM.TOP + "\\a.py"
                out.append(i)
            return out
        from unittest import mock
        with mock.patch.object(zipfile.ZipFile, "infolist", fake_infolist):
            rec, inp = self.go(good_bundle())
        self.assertEqual((rec["member_check"], inp), ("FAIL", {}))

    def test_missing_manifest(self):
        files = good_bundle()
        del files[BM.MANIFEST_MEMBER]
        rec, _ = self.go(files)
        self.assertEqual(rec["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()

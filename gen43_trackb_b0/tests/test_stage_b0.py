"""Registered-certificate tests for B0 (package v5 7.4 T-O1LINK and section 12).  They run the whole B0 pipeline
(run_b0.run: M0, generation, one verify_batch, regression, controls, T-O1LINK) once, and check each criterion in
its own test, so a single failure is reported on its own line.

They need the frozen bundle; otherwise they are SKIPPED (not passed):
  set GEN43_B0_ZIP=<path to rarita-schwinger-off-slice_github_2026-11-25_2230.zip>
  set GEN43_B0_DIGEST=5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4
Runtime: a few minutes.
"""
import json
import os
import shutil
import tempfile
import unittest

ZIP, DIG = os.environ.get("GEN43_B0_ZIP"), os.environ.get("GEN43_B0_DIGEST")


@unittest.skipUnless(ZIP and DIG, "GEN43_B0_ZIP / GEN43_B0_DIGEST not set: registered-certificate tests skipped")
class TStageB0(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from gen43_trackb_b0 import run_b0
        cls.tmp = tempfile.mkdtemp(prefix="b0test_")
        cls.code = run_b0.run(ZIP, DIG, os.path.join(cls.tmp, "out"), log=lambda *a: None)
        with open(os.path.join(cls.tmp, "out", "deterministic", "b0_report.json"), encoding="utf-8") as f:
            cls.R = json.load(f)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_m0_and_batch_structure(self):
        self.assertEqual(self.R["m0_status"], "PASS")
        self.assertEqual(self.R["batch_structure_status"], "PASS")

    def test_positives_certified(self):
        self.assertEqual(len(self.R["positives"]), 28)
        self.assertTrue(self.R["positives_all_certified"], self.R["positives"])

    def test_regression_328(self):
        self.assertTrue(self.R["regression_existing_verdicts_match_reference"])
        self.assertTrue(self.R["regression_existing_certificate_hashes_match_reference"])

    def test_preregistered_controls_as_expected(self):
        bad = [r for r in self.R["controls"] if r["pre_registered"] and not r["pass"]]
        self.assertEqual(bad, [])

    def test_preregistered_controls_all_built(self):
        self.assertEqual(self.R["pre_registered_controls_not_built"], [], self.R.get("control_notes"))

    def test_supplementary_controls_as_expected(self):
        bad = [r for r in self.R["controls"] if not r["pre_registered"] and not r["pass"]]
        self.assertEqual(bad, [])

    def test_t_o1link(self):
        self.assertTrue(self.R["t_o1link_pass"], {k: v for k, v in self.R["t_o1link"].items() if not v})


if __name__ == "__main__":
    unittest.main()

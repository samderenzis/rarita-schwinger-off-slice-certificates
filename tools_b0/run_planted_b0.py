"""Run the planted-bug checks for B0 (package v5 section 12, command 4).  Supplementary; not a proof.

  1. the unchanged tools/planted_bug_runner.py --suite all (the 147 frozen mutants; expected COMPLETE_PASS 147/147),
     output in <out>/frozen_147;
  2. tools_b0/planted_bug_check_b0.py (group B7), output in <out>/b7.
Both outputs are kept.  The exit code is 0 only if both report COMPLETE_PASS.

Usage (from the release root):
  python tools_b0/run_planted_b0.py --zip <zip> --owner-zip-digest <sha256> [--out b0_planted_out] [--workers N]
"""
import argparse
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    ap.add_argument("--owner-zip-digest", required=True)
    ap.add_argument("--out", default="b0_planted_out")
    ap.add_argument("--workers", type=int, default=None)
    ap.add_argument("--skip-frozen", action="store_true", help="development only: skip the 147 frozen mutants")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    wk = ["--workers", str(a.workers)] if a.workers else []
    codes = {}
    if not a.skip_frozen:
        print("== 1/2  frozen planted-bug runner (147 mutants)", flush=True)
        codes["frozen_147"] = subprocess.call(
            [sys.executable, os.path.join(ROOT, "tools", "planted_bug_runner.py"), "--zip", a.zip,
             "--owner-zip-digest", a.owner_zip_digest, "--suite", "all", "--out", os.path.join(a.out, "frozen_147")]
            + wk, cwd=ROOT)
    print("== 2/2  B0 planted-bug group B7", flush=True)
    codes["b7"] = subprocess.call(
        [sys.executable, os.path.join(ROOT, "tools_b0", "planted_bug_check_b0.py"), "--zip", a.zip,
         "--owner-zip-digest", a.owner_zip_digest, "--out", os.path.join(a.out, "b7")] + wk, cwd=ROOT)
    print("exit codes:", codes)
    ok = all(v == 0 for v in codes.values()) and not a.skip_frozen
    print("RUN_PLANTED_B0:", "COMPLETE_PASS" if ok else "NOT COMPLETE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

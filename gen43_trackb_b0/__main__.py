"""python -m gen43_trackb_b0 run --zip <frozen bundle zip> --owner-zip-digest <sha256> --out <folder>"""
import argparse
import sys

from .run_b0 import run


def main(argv=None):
    ap = argparse.ArgumentParser(prog="gen43_trackb_b0")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="M0, generate, verify (B0), controls, report")
    r.add_argument("--zip", required=True)
    r.add_argument("--owner-zip-digest", required=True)
    r.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "run":
        return run(a.zip, a.owner_zip_digest, a.out)
    return 2


if __name__ == "__main__":
    sys.exit(main())

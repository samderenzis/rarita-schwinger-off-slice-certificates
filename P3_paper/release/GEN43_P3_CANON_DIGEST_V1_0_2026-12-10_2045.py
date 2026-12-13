"""GEN43 canonical-content digests, version 1.0 (2026-12-10).

Prints one canonical-content digest per file given, so that a digest does not depend on line endings
(Windows CRLF or Linux LF) or, for JSON, on indentation and key order. Reads the files only. Standard library only,
Python 3.8 or later.

  gen43-canon/1       for files ending .json: parse as UTF-8 JSON (a leading BOM ignored), re-serialise with
                      json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True), SHA-256 of those
                      ASCII bytes. (The same definition as in GEN43_P3_WITNESS_CHECK_V1_2_2026-12-10_2010.py.)
  gen43-canon-text/1  for every other file (Markdown records, .txt): decode as UTF-8 (strict), drop a leading BOM,
                      replace CRLF and then any lone CR by LF, SHA-256 of the UTF-8 bytes. Nothing else changes
                      (no trimming of spaces or blank lines). For a file that already has LF endings and no BOM this
                      equals the plain SHA-256 of the file.

Usage:  python GEN43_P3_CANON_DIGEST_V1_0_2026-12-10_2045.py FILE [FILE ...]
Output: one line per file: <digest>  <rule>  <file name>, then a self-test line. Exit 0 if every file was read.
"""
import hashlib
import json
import os
import sys

VERSION = "gen43-canon-digest 1.0 (2026-12-10)"


def canon_json(raw):
    text = raw.decode("utf-8")
    if text.startswith("﻿"):
        text = text[1:]
    obj = json.loads(text)
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
                          .encode("ascii")).hexdigest()


def canon_text(raw):
    text = raw.decode("utf-8")
    if text.startswith("﻿"):
        text = text[1:]
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def digest(name, raw):
    if name.lower().endswith(".json"):
        return canon_json(raw), "gen43-canon/1"
    return canon_text(raw), "gen43-canon-text/1"


def self_test():
    t = "# Title\nline one\nθ = 1\n"
    lf = t.encode("utf-8")
    ok = (canon_text(lf) == canon_text(lf.replace(b"\n", b"\r\n")) == canon_text(b"\xef\xbb\xbf" + lf)
          == hashlib.sha256(lf).hexdigest() and canon_text(lf) != canon_text(lf + b" "))
    j = b'{"b": 2, "a": [1, {"d": 4, "c": 3}]}'
    ok = ok and canon_json(j) == canon_json(b'{"a":[1,{"c":3,"d":4}],\r\n "b":2}') != canon_json(b'{"a":[1],"b":2}')
    return ok


def main(argv):
    if sys.version_info < (3, 8):
        sys.stderr.write("Python 3.8 or later is required\n")
        return 2
    if not argv:
        sys.stderr.write(__doc__)
        return 2
    out = [VERSION]
    for p in argv:
        with open(p, "rb") as fh:
            raw = fh.read()
        h, rule = digest(p, raw)
        out.append("%s  %-18s %s" % (h, rule, os.path.basename(p)))
    st = self_test()
    out.append("self-test: %s" % ("PASS" if st else "FAIL"))
    sys.stdout.flush()
    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8"))
    return 0 if st else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

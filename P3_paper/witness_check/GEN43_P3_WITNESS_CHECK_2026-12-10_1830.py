"""GEN43 Paper 3 witness check, version 1.0 (2026-12-10).

Checks each row of Paper 3 draft v0.7, Appendix A ("Exact witnesses and their sources") against the existing
source files, exactly. Permitted by write-up outline v3, section 4c: "a short, disclosed, deterministic script that
checks a displayed witness against its existing certificate". It reads existing files only. It searches for nothing,
adds no points and computes no new classification. The only arithmetic is exact (fractions.Fraction): the sign of a
displayed quadratic at the ends of a displayed interval, and the root of a displayed linear factor.

Standard library only (Python 3.8+). Deterministic: the report contains no paths, times or machine data.

Usage (one line):
  python GEN43_P3_WITNESS_CHECK_2026-12-10_1830.py --cert CERT_REPO_DIR --s2 STAGE2_OUT_DIR --run2 RUN2_OUT_DIR
    CERT_REPO_DIR   root of the rarita-schwinger-off-slice-certificates snapshot (2026-12-03 00:22)
    STAGE2_OUT_DIR  out_stage2_run1 (from GEN43_P3_STAGE_2_RUN1_OUTPUTS_2026-12-07_1430.zip)
    RUN2_OUT_DIR    out_stage34_run2 (from GEN43_P3_STAGE_34_RUN2_OUTPUTS_2026-12-08_2100.zip)
  Optional: --out REPORT.txt writes the report as well (UTF-8, LF line endings).
Exit status 0 only if every check and the self-test pass.

Canonical-content digest (gen43-canon/1): parse the JSON file (UTF-8, a leading BOM ignored), re-serialise it with
json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True), and take SHA-256 of those ASCII bytes.
Nothing is dropped. Line endings, indentation and key order do not change it; any change of content does.
(This differs from tools/repro_digest2.py of Stage 2, which also removes timing fields.)
"""
import argparse
import copy
import hashlib
import json
import os
import sys
from fractions import Fraction

VERSION = "gen43-p3-witness-check 1.0 (2026-12-10)"

# ---------------------------------------------------------------------------------------------------------------
# What Appendix A of draft v0.7 displays (GEN43_P3_PAPER3_DRAFT_V0_7_2026-12-10_1855.md), copied by hand.
# Polynomials are ascending coefficient lists [c0, c1, c2], i.e. c0 + c1*theta + c2*theta^2.
# ---------------------------------------------------------------------------------------------------------------
DISPLAYED = {
    "W1": {  # Witness 1 (+r, w = 823/47648)
        "w": "823/47648",
        "tau": "0",
        "interval": ["-2", "-1"],
        "poly": ["600/1489", "3/2", "1"],          # theta^2 + (3/2) theta + 600/1489
        "m_Q": 1,
        "ranks": [12, 8, 7, 7],
        "type": "J2+3J1",
        "sha256_l5": "45cbbeb641fb274cedba21ad6b0e62be0d45912c71d55af9b2655e3a76a6631e",
        "sha256_result": "77264bdb25c874c0dc36ea5c735fd2147d7219a1fa66a4101facd0d9de274c54",
    },
    "W2": {  # Witness 2 (+r, b2 = 1, line 1)
        "poly": ["-1778", "4467", "2978"],          # 2978 theta^2 + 4467 theta - 1778
        "interval": ["-59865/32768", "-14965/8192"],
        "ranks_prefix": [12, 8, 7, 7],               # "generic ranks 12, 8, 7, 7, ..."
        "sha256_E2": "250bc87034e6582e4dedf11af5d0c6c894196d8bb42c3102e23805cd9ca236e1",
        "sha256_N": "cb047a49f8772172febd9392cb45c1a9dafbeeb88eac2c256faff1f866eb72b7",
    },
    "NODE": {  # m_Q = 2 node (section 8.2)
        "taus": ["1/10", "-1/10"],
        "theta": "0",
        "m_Q": 2,
        "ranks": [12, 8, 6, 6],
        "type": "2J2+2J1",
    },
}

# Context values stated elsewhere in the paper (brief and Appendix C row 37 / row 46), not in Appendix A itself.
CONTEXT = {"W1_b2": "1/3", "W2_b2": "1", "W2_w": "823/47648", "m2": "823/142944"}

# Source files, relative to the three directories.
SRC = {
    "l5": ("cert", "P3_phase1/S1_sweep/reference_outputs/jobs/wit/l5.json"),
    "result": ("cert", "P3_phase1/S1_sweep/reference_outputs/jobs/wit/result.json"),
    "cert_sums": ("cert", "P3_phase1/SHA256SUMS"),
    "E2": ("s2", "line_E2_1.json"),
    "N": ("s2", "line_N_1.json"),
    "lines": ("s2", "lines.json"),
    "route_E2": ("s2", "route_E2.json"),
    "route_N": ("s2", "route_N.json"),
    "s2_manifest": ("s2", "manifest_output.json"),
    "g4d": ("run2", "g4d/g4d_S1_wit.json"),
    "run2_manifest": ("run2", "manifest_output.json"),
}
JSON_KEYS = ["l5", "result", "E2", "N", "lines", "route_E2", "route_N", "s2_manifest", "g4d", "run2_manifest"]
DIGEST_KEYS = ["l5", "result", "E2", "N", "g4d"]   # the files Appendix A cites


# ---------------------------------------------------------------------------------------------------------------
def F(x):
    return Fraction(str(x))


def peval(coeffs, x):
    return sum(F(c) * x ** i for i, c in enumerate(coeffs))


def canon_bytes(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def canon_digest_text(text):
    if text.startswith("﻿"):
        text = text[1:]
    return hashlib.sha256(canon_bytes(json.loads(text))).hexdigest()


def load(dirs):
    src = {"raw": {}, "json": {}, "text": {}}
    for key, (root, rel) in SRC.items():
        path = os.path.join(dirs[root], *rel.split("/"))
        with open(path, "rb") as fh:
            raw = fh.read()
        src["raw"][key] = raw
        text = raw.decode("utf-8")
        src["text"][key] = text
        if key in JSON_KEYS:
            src["json"][key] = json.loads(text[1:] if text.startswith("﻿") else text)
    return src


class Checks:
    def __init__(self):
        self.rows = []

    def add(self, cid, ok, what, found):
        self.rows.append((cid, "PASS" if ok else "FAIL", what, found))

    def passed(self):
        return all(r[1] == "PASS" for r in self.rows)


def fr_list(xs):
    return [F(x) for x in xs]


def quad_isolates_one_root(poly, interval):
    """Exact: p(a) * p(b) < 0 for a degree-2 polynomial means exactly one root in the open interval (a, b)."""
    a, b = F(interval[0]), F(interval[1])
    pa, pb = peval(poly, a), peval(poly, b)
    return a < b and F(poly[2]) != 0 and pa * pb < 0, (pa, pb)


# ---------------------------------------------------------------------------------------------------------------
def check_all(disp, src):
    c = Checks()
    J = src["json"]
    l5, res, E2, N, g4d = J["l5"], J["result"], J["E2"], J["N"], J["g4d"]

    # ---------- Witness 1 ----------
    d = disp["W1"]
    c.add("W1-w", F(l5.get("w")) == F(d["w"]) and F(res.get("w_expected")) == F(d["w"])
          and F(res.get("w_readback")) == F(d["w"]) and res.get("mu") == "sqrt(%s)" % d["w"],
          "w = mu^2 = %s (l5.w, result.w_expected, result.w_readback, result.mu)" % d["w"],
          "l5.w=%s; w_expected=%s; w_readback=%s; mu=%s" % (l5.get("w"), res.get("w_expected"),
                                                             res.get("w_readback"), res.get("mu")))
    match = [e for e in l5.get("rational_candidates", [])
             if F(e["tau"]) == F(d["tau"]) and fr_list(e["interval"]) == fr_list(d["interval"])]
    ok = len(match) == 1
    e = match[0] if ok else {}
    c.add("W1-row", ok, "exactly one l5.rational_candidates entry with tau = %s and interval [%s, %s]"
          % (d["tau"], d["interval"][0], d["interval"][1]), "%d found" % len(match))
    c.add("W1-poly", ok and fr_list(e["p"]) == fr_list(d["poly"]),
          "its polynomial p = %s (ascending)" % d["poly"], str(e.get("p")))
    c.add("W1-mQ", ok and e.get("m_Q") == d["m_Q"], "m_Q = %d" % d["m_Q"], str(e.get("m_Q")))
    c.add("W1-ranks", ok and e.get("ranks") == d["ranks"], "ranks = %s" % d["ranks"], str(e.get("ranks")))
    c.add("W1-type", ok and e.get("type") == d["type"] and e.get("L3") == d["type"] and e.get("valid") is True,
          "type = L3 = %s, valid" % d["type"], "type=%s L3=%s valid=%s" % (e.get("type"), e.get("L3"), e.get("valid")))
    iso, (pa, pb) = quad_isolates_one_root(d["poly"], d["interval"])
    c.add("W1-root", iso, "displayed polynomial changes sign on the displayed interval (exactly one root inside)",
          "p(a)=%s, p(b)=%s" % (pa, pb))
    summ = [r for r in res.get("rational_candidate_points", [])
            if F(r["tau"]) == F(d["tau"]) and r.get("type") == d["type"] and r.get("m_Q") == d["m_Q"]
            and r.get("valid") is True]
    c.add("W1-summary", len(summ) >= 1 and res.get("label") == "EXACT-GEN" and res.get("status") == "COMPLETE",
          "result.rational_candidate_points lists tau = 0, %s, m_Q = 1; label EXACT-GEN; status COMPLETE" % d["type"],
          "%d matching rows; label=%s; status=%s" % (len(summ), res.get("label"), res.get("status")))
    g = [x for x in g4d.get("entries", [])
         if F(x["tau"]) == F(d["tau"]) and fr_list(x["interval"]) == fr_list(d["interval"])]
    gx = g[0] if len(g) == 1 else {}
    c.add("W1-G4d", len(g) == 1 and fr_list(gx.get("p", [])) == fr_list(d["poly"]) and gx.get("ok") is True
          and gx.get("ranks_N") == d["ranks"] and gx.get("ranks_recorded") == d["ranks"]
          and gx.get("type_N") == d["type"] and gx.get("m_Q_recorded") == d["m_Q"],
          "second source agrees: Stage 3/4 run 2 G4-d record for S1_wit, same entry (route N ranks and type)",
          "%d entries; ok=%s ranks_N=%s type_N=%s" % (len(g), gx.get("ok"), gx.get("ranks_N"), gx.get("type_N")))
    c.add("W1-b2", g4d.get("point") == "S1_wit" and F(g4d.get("b2")) == F(CONTEXT["W1_b2"])
          and F(g4d.get("w")) == F(d["w"]) and F(g4d.get("m2")) == F(CONTEXT["m2"]),
          "context: G4-d record states point S1_wit, b2 = %s, m2 = %s, w = %s" % (CONTEXT["W1_b2"], CONTEXT["m2"], d["w"]),
          "point=%s b2=%s m2=%s w=%s" % (g4d.get("point"), g4d.get("b2"), g4d.get("m2"), g4d.get("w")))

    # ---------- Witness 2 ----------
    d = disp["W2"]
    for route, L in (("E2", E2), ("N", N)):
        fld = L.get("field", {})
        c.add("W2-%s-line" % route, L.get("line") == 1 and L.get("route") == route and L.get("mut") is None,
              "line 1, route %s, not a mutant" % route,
              "line=%s route=%s mut=%s" % (L.get("line"), L.get("route"), L.get("mut")))
        c.add("W2-%s-poly" % route, fr_list(fld.get("minpoly_c0_c1_c2", [])) == fr_list(d["poly"])
              and fld.get("irreducible_over_Q") is True,
              "theta minimal polynomial = %s (ascending), irreducible over Q" % d["poly"],
              "%s irreducible=%s" % (fld.get("minpoly_c0_c1_c2"), fld.get("irreducible_over_Q")))
        c.add("W2-%s-interval" % route, fr_list(fld.get("interval", [])) == fr_list(d["interval"])
              and fld.get("interval_isolates_one_root") is True,
              "isolating interval = [%s, %s]" % tuple(d["interval"]),
              "%s isolates=%s" % (fld.get("interval"), fld.get("interval_isolates_one_root")))
        grs = L.get("generic_rank_sequence", [])
        c.add("W2-%s-ranks" % route, grs[:len(d["ranks_prefix"])] == d["ranks_prefix"]
              and L.get("generic_type") == "J2+3J1" and L.get("m_gen") == 1,
              "generic ranks begin %s; generic type J2+3J1; m_gen = 1" % d["ranks_prefix"],
              "%s... type=%s m_gen=%s" % (grs[:6], L.get("generic_type"), L.get("m_gen")))
        roots, inside, undecided = [], [], []
        for x in L.get("E", []):
            r = x.get("root", [None, None])
            if r[0] != "exact":
                undecided.append(r)
                continue
            roots.append(r[1])
            if -1 < F(r[1]) < 1:
                inside.append(r[1])
        c.add("W2-%s-E" % route, not inside and not undecided and L.get("extraneous_norm_roots") == [],
              "E intersect (-1, 1) is empty (every exceptional root exact and outside (-1, 1))",
              "E roots=%s; inside=%s; undecided=%d" % (roots, inside, len(undecided)))
    same = all(E2.get(k) == N.get(k) for k in
               ("field", "generic_rank_sequence", "generic_type", "E", "endpoints", "d0_on_line", "m_gen"))
    c.add("W2-agree", same, "routes E2 and N agree (field, generic ranks and type, E, endpoints, d0 on line)",
          "agree" if same else "differ")
    iso, (pa, pb) = quad_isolates_one_root(d["poly"], d["interval"])
    c.add("W2-root", iso, "displayed polynomial changes sign on the displayed interval (exactly one root inside)",
          "p(a)=%s, p(b)=%s" % (pa, pb))
    ln = [x for x in J["lines"] if x.get("k") == 1]
    lx = ln[0] if len(ln) == 1 else {}
    c.add("W2-lines", len(ln) == 1 and fr_list(lx.get("coeffs", [])) == fr_list(d["poly"])
          and [F(lx.get("lo")), F(lx.get("hi"))] == fr_list(d["interval"]),
          "lines.json line k = 1 has the same polynomial and interval", str(lx.get("coeffs")))
    pts = [J["route_E2"].get("point", {}), J["route_N"].get("point", {})]
    c.add("W2-b2", all(F(p.get("b2")) == F(CONTEXT["W2_b2"]) and F(p.get("w")) == F(CONTEXT["W2_w"])
                       and F(p.get("m2")) == F(CONTEXT["m2"]) for p in pts),
          "context: route_E2.json and route_N.json state b2 = %s, m2 = %s, w = %s"
          % (CONTEXT["W2_b2"], CONTEXT["m2"], CONTEXT["W2_w"]), str(pts))

    # ---------- m_Q = 2 node ----------
    d = disp["NODE"]
    rat = [x for x in res.get("mQ_ge2", []) if x.get("kind") == "rational tau*"]
    c.add("NODE-count", len(rat) == len(d["taus"]),
          "result.mQ_ge2 has exactly %d rational tau* entries" % len(d["taus"]), "%d" % len(rat))
    for tau in d["taus"]:
        ent = [x for x in rat if len(x.get("factor_full", [])) == 2
               and -F(x["factor_full"][0]) / F(x["factor_full"][1]) == F(tau)]
        x = ent[0] if len(ent) == 1 else {}
        p = (x.get("points") or [{}])
        q = p[0] if len(p) == 1 else {}
        c.add("NODE-%s-factor" % tau, len(ent) == 1 and x.get("status") == "SETTLED" and x.get("real_points") == 1,
              "a linear factor with root tau = %s, SETTLED, one real point" % tau,
              "%d entries; status=%s; real_points=%s" % (len(ent), x.get("status"), x.get("real_points")))
        c.add("NODE-%s-point" % tau, F(q.get("tau", "99")) == F(tau) and fr_list(q.get("p", [])) == fr_list(["-" + d["theta"] if d["theta"] != "0" else "0", "1"])
              and fr_list(q.get("interval", [])) == [F(d["theta"]), F(d["theta"])]
              and q.get("m_Q") == d["m_Q"] and q.get("ranks") == d["ranks"] and q.get("type") == d["type"]
              and q.get("L3b") == d["type"] and q.get("d0_nonzero") is True and q.get("valid") is True
              and q.get("slice_theta_zero") is True,
              "point: theta = %s exactly, m_Q = %d, ranks %s, %s (= L3b), d0 != 0, on the slice"
              % (d["theta"], d["m_Q"], d["ranks"], d["type"]),
              "p=%s interval=%s m_Q=%s ranks=%s type=%s L3b=%s" % (q.get("p"), q.get("interval"), q.get("m_Q"),
                                                                    q.get("ranks"), q.get("type"), q.get("L3b")))
        gg = [y for y in g4d.get("entries", []) if F(y["tau"]) == F(tau)
              and fr_list(y["interval"]) == [F(d["theta"]), F(d["theta"])]]
        y = gg[0] if len(gg) == 1 else {}
        erc = y.get("exact_root_checks", {})
        c.add("NODE-%s-G4d" % tau, len(gg) == 1 and y.get("ok") is True and y.get("ranks_N") == d["ranks"]
              and y.get("ranks_recorded") == d["ranks"] and y.get("type_N") == d["type"]
              and y.get("m_Q_recorded") == d["m_Q"] and len(erc) == 4 and all(v is True for v in erc.values()),
              "second source: G4-d re-check at tau = %s, theta = %s (route N ranks, type, exact root checks)"
              % (tau, d["theta"]),
              "%d entries; ok=%s ranks_N=%s type_N=%s exact_root_checks=%s"
              % (len(gg), y.get("ok"), y.get("ranks_N"), y.get("type_N"), erc))
    c.add("G4d-pass", g4d.get("pass") is True and g4d.get("fails") == [], "G4-d record for S1_wit: pass, no fails",
          "pass=%s fails=%s" % (g4d.get("pass"), g4d.get("fails")))

    # ---------- SHA-256 values ----------
    raw = src["raw"]
    sha = {k: hashlib.sha256(raw[k]).hexdigest() for k in ("l5", "result", "E2", "N", "g4d")}
    for k, disp_key in (("l5", ("W1", "sha256_l5")), ("result", ("W1", "sha256_result")),
                        ("E2", ("W2", "sha256_E2")), ("N", ("W2", "sha256_N"))):
        want = disp[disp_key[0]][disp_key[1]]
        crlf = b"\r\n" in raw[k]
        c.add("SHA-%s" % k, sha[k] == want, "raw-byte SHA-256 of %s equals the displayed value" % SRC[k][1],
              sha[k] + (" (file has CRLF line endings: compare the canonical digests instead)" if crlf else ""))
    sums = {}
    for line in src["text"]["cert_sums"].splitlines():
        parts = line.strip().split()
        if len(parts) == 2:
            sums[parts[1].lstrip("*")] = parts[0].lower()
    for k in ("l5", "result"):
        rel = SRC[k][1][len("P3_phase1/"):]
        c.add("SUMS-%s" % k, sums.get(rel) == disp["W1"]["sha256_" + k],
              "certificates repo P3_phase1/SHA256SUMS lists the displayed value for %s" % rel, str(sums.get(rel)))
    s2m = J["s2_manifest"].get("outputs", {})
    for k, key in (("E2", "sha256_E2"), ("N", "sha256_N")):
        c.add("SUMS-%s" % k, s2m.get(SRC[k][1]) == disp["W2"][key],
              "Stage 2 manifest_output.json lists the displayed value for %s" % SRC[k][1], str(s2m.get(SRC[k][1])))
    r2m = J["run2_manifest"].get("outputs", J["run2_manifest"])
    c.add("SUMS-g4d", r2m.get(SRC["g4d"][1]) == sha["g4d"],
          "run-2 manifest_output.json lists the file's SHA-256 for %s" % SRC["g4d"][1], str(r2m.get(SRC["g4d"][1])))
    return c


# ---------------------------------------------------------------------------------------------------------------
def self_test(src):
    """(a) canonical digests ignore CRLF/LF and indentation; (b) planted wrong values and planted source defects
    must each make the check FAIL."""
    out = []
    for k in DIGEST_KEYS:
        t = src["text"][k]
        lf = t.replace("\r\n", "\n")
        crlf = lf.replace("\n", "\r\n")
        reind = json.dumps(json.loads(lf), indent=4)
        ok = canon_digest_text(lf) == canon_digest_text(crlf) == canon_digest_text(reind) == canon_digest_text(t)
        out.append(("CANON-%s" % k, ok))
    mutants = [
        ("M1 W1 ranks 12,8,7,6", lambda d, s: d["W1"].__setitem__("ranks", [12, 8, 7, 6]), "W1-ranks"),
        ("M2 W1 poly c0 600/1498", lambda d, s: d["W1"]["poly"].__setitem__(0, "600/1498"), "W1-poly"),
        ("M3 W1 interval [-1, 0]", lambda d, s: d["W1"].__setitem__("interval", ["-1", "0"]), "W1-row"),
        ("M4 W1 w 823/47649", lambda d, s: d["W1"].__setitem__("w", "823/47649"), "W1-w"),
        ("M5 W2 poly c1 4476", lambda d, s: d["W2"]["poly"].__setitem__(1, "4476"), "W2-E2-poly"),
        ("M6 W2 interval hi -14966/8192", lambda d, s: d["W2"]["interval"].__setitem__(1, "-14966/8192"),
         "W2-E2-interval"),
        ("M7 W2 swapped coefficients", lambda d, s: d["W2"].__setitem__("poly", ["2978", "4467", "-1778"]),
         "W2-N-poly"),
        ("M8 NODE ranks 12,8,6,5", lambda d, s: d["NODE"].__setitem__("ranks", [12, 8, 6, 5]), "NODE-1/10-point"),
        ("M9 NODE theta 1/10", lambda d, s: d["NODE"].__setitem__("theta", "1/10"), "NODE-1/10-point"),
        ("M10 W1 SHA one digit", lambda d, s: d["W1"].__setitem__("sha256_l5", "55" + d["W1"]["sha256_l5"][2:]),
         "SHA-l5"),
        ("M11 source: E root 1/2 in line N", lambda d, s: s["json"]["N"]["E"].append(
            {"root": ["exact", "1/2"]}), "W2-N-E"),
        ("M12 source: E2 rank 4th entry 6", lambda d, s: s["json"]["E2"]["generic_rank_sequence"].__setitem__(3, 6),
         "W2-E2-ranks"),
    ]
    for name, mutate, cid in mutants:
        d, s = copy.deepcopy(DISPLAYED), copy.deepcopy(src)
        mutate(d, s)
        rows = {r[0]: r[1] for r in check_all(d, s).rows}
        out.append((name, rows.get(cid) == "FAIL"))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=VERSION)
    ap.add_argument("--cert", required=True)
    ap.add_argument("--s2", required=True)
    ap.add_argument("--run2", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    src = load({"cert": a.cert, "s2": a.s2, "run2": a.run2})
    checks = check_all(DISPLAYED, src)
    st = self_test(src)

    lines = [VERSION, "Checks Paper 3 draft v0.7, Appendix A, against its source files.", ""]
    for cid, status, what, found in checks.rows:
        lines.append("%s  %-16s %s" % (status, cid, what))
        lines.append("      found: %s" % found)
    lines += ["", "Canonical-content digests (gen43-canon/1) of the cited source files:"]
    for k in DIGEST_KEYS:
        lines.append("%s  %s" % (canon_digest_text(src["text"][k]), SRC[k][1]))
    lines += ["", "Self-test (canonical digests ignore line endings; planted errors must be detected):"]
    for name, ok in st:
        lines.append("%s  %s" % ("PASS" if ok else "FAIL", name))
    n_fail = sum(1 for r in checks.rows if r[1] == "FAIL") + sum(1 for _, ok in st if not ok)
    verdict = "ALL PASS" if n_fail == 0 else "%d FAILED" % n_fail
    lines += ["", "Checks: %d; self-test items: %d; result: %s" % (len(checks.rows), len(st), verdict)]
    body = "\n".join(lines) + "\n"
    report_digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    full = body + "REPORT DIGEST (SHA-256 of all lines above): %s\n" % report_digest
    sys.stdout.write(full)
    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(full)
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

"""GEN43 Paper 3 witness check, version 1.2 (release version, 2026-12-10). Reviewed as release candidate RC2
(GEN43_P3_WITNESS_CHECK_RC2_2026-12-10_1945.py); this file adds the three R3 changes only.

Checks each row of Paper 3 draft v0.7, Appendix A ("Exact witnesses and their sources"), against the existing
source files, exactly. Permitted by write-up outline v3, section 4c: "a short, disclosed, deterministic script that
checks a displayed witness against its existing certificate". It reads existing files only. It searches for nothing,
adds no points and computes no new classification.

Arithmetic performed (all exact, fractions.Fraction): (1) the value of each displayed quadratic at the two ends of
its displayed interval, and the sign of their product; (2) the root -c0/c1 of each recorded linear factor in tau.
Everything else is comparison of recorded values with displayed or expected values (rationals are compared and
ordered as exact Fractions; no floating point is used).

The displayed values (DISPLAYED) were copied by hand from Appendix A. The script also confirms the transcription:
it reads the v0.7 Markdown file itself (SHA-256 checked), renders each Appendix A row from DISPLAYED together with
the separately pinned CONTEXT["W2_b2"] (b2 = 1, shown in the witness 2 label) (render_rows), and requires that exact
text in Appendix A. So the paper's row and DISPLAYED cannot disagree without a FAIL. CONTEXT["W2_b2"] is also checked
against route_E2.json and route_N.json (check W2-b2).

Standard library only. Python 3.8 or later. Deterministic: the report contains no paths, times, machine data or
Python dict reprs; it is built as one UTF-8 / LF byte string, and the same bytes are hashed, printed (to the binary
stdout, so Windows does not translate line endings) and, with --out, written to a file.

Usage (one line):
  python GEN43_P3_WITNESS_CHECK_V1_2_2026-12-10_2010.py --paper PAPER_MD --cert CERT_REPO_DIR --s2 STAGE2_OUT_DIR
         --run2 RUN2_OUT_DIR [--out REPORT.txt]
    PAPER_MD        GEN43_P3_PAPER3_DRAFT_V0_7_2026-12-10_1855.md
    CERT_REPO_DIR   root of the rarita-schwinger-off-slice-certificates snapshot (2026-12-03 00:22)
    STAGE2_OUT_DIR  out_stage2_run1 (from GEN43_P3_STAGE_2_RUN1_OUTPUTS_2026-12-07_1430.zip)
    RUN2_OUT_DIR    out_stage34_run2 (from GEN43_P3_STAGE_34_RUN2_OUTPUTS_2026-12-08_2100.zip)
Exit status 0 only if every check and every self-test item pass.

Canonical-content digest (gen43-canon/1): parse the JSON file as UTF-8 (a leading BOM ignored), re-serialise it with
json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True), and take SHA-256 of those ASCII bytes.
Nothing is dropped. Line endings, indentation and key order do not change it; any change of content does.
The release states these digests; the script compares them with the pinned values in PINNED_CANON.
(Stage 2's tools/repro_digest2.py is a different digest: it also removes timing fields.)
"""
import argparse
import copy
import hashlib
import json
import os
import sys
from fractions import Fraction

VERSION = "gen43-p3-witness-check 1.2 (2026-12-10)"

# ---------------------------------------------------------------------------------------------------------------
# Appendix A of draft v0.7, copied by hand. Polynomials are ascending lists [c0, c1, c2] = c0 + c1*theta + c2*theta^2.
# ---------------------------------------------------------------------------------------------------------------
DISPLAYED = {
    "W1": {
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
    "W2": {
        "poly": ["-1778", "4467", "2978"],          # 2978 theta^2 + 4467 theta - 1778
        "interval": ["-59865/32768", "-14965/8192"],
        "ranks_prefix": [12, 8, 7, 7],               # "generic ranks 12, 8, 7, 7, ..."
        "sha256_E2": "250bc87034e6582e4dedf11af5d0c6c894196d8bb42c3102e23805cd9ca236e1",
        "sha256_N": "cb047a49f8772172febd9392cb45c1a9dafbeeb88eac2c256faff1f866eb72b7",
    },
    "NODE": {
        "taus": ["1/10", "-1/10"],
        "theta": "0",
        "m_Q": 2,
        "ranks": [12, 8, 6, 6],
        "type": "2J2+2J1",
    },
}

# The exact Appendix A text that DISPLAYED transcribes (row data cells and SHA-256 cells of draft v0.7).
PAPER = {
    "sha256": "8055446a96269b377e3381f85c4a2b91ffed86f0ccf43721244a1aadd8c9d5b4",
}

# Context stated elsewhere in the paper (Appendix C rows 37 and 46), not in Appendix A.
CONTEXT = {"W1_b2": "1/3", "W2_b2": "1", "W2_w": "823/47648", "m2": "823/142944"}

# Expected source structure beyond the displayed values.
EXPECTED = {
    "W1_tau0_rows": 4,                      # the tau = 0 slice has 4 recorded crossings (l5 rational_candidates)
    "W2_E_roots": ["-1", "1"],              # the exceptional set of line 1: exact roots -1 and 1 only
    "W2_endpoints": ["-1", "1"],
    "G4D_exact_keys": ["d0_of_x_nonzero", "g_of_x_is_0", "p_linear", "p_of_x_is_0"],
    "W2_agree_keys": ["field", "generic_rank_sequence", "generic_type", "m_gen", "E", "endpoints", "d0_on_line"],
}

# Canonical-content digests (gen43-canon/1) of the cited source files, pinned from the builder's run of 1.0.
PINNED_CANON = {
    "l5": "1325943e8931468d133449d85fb25e22b7c4a15f29eecaa4c969d4a6a694097a",
    "result": "30dcedbb6fd8a2052bdf2f063509016aaf6366d1f289d463d99c29e4643431ef",
    "E2": "4983853c6227833ba1476f8121a434c7f9ece0195c755d07432d5ed2412738d6",
    "N": "7350cdbcf4757b4f7245387b5a78499f2978466a81698ea08f2c5bfa969c09d6",
    "g4d": "2f229aa0998639828aba25430eda2f970cf991e191f499de8e13618cb518f783",
}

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
DIGEST_KEYS = ["l5", "result", "E2", "N", "g4d"]


# ---------------------------------------------------------------------------------------------------------------
def F(x):
    return Fraction(str(x))


def fr_list(xs):
    return [F(x) for x in xs]


def peval(coeffs, x):
    return sum(F(c) * x ** i for i, c in enumerate(coeffs))


def canon_bytes(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def canon_digest_text(text):
    if text.startswith("﻿"):
        text = text[1:]
    return hashlib.sha256(canon_bytes(json.loads(text))).hexdigest()


def show(x):
    """Deterministic rendering of a value for the report (sorted keys, no Python reprs)."""
    return json.dumps(x, sort_keys=True, ensure_ascii=True)


def lf(b):
    return b.replace(b"\r\n", b"\n")


def load(dirs, paper_path):
    src = {"raw": {}, "json": {}, "text": {}}
    for key, (root, rel) in SRC.items():
        with open(os.path.join(dirs[root], *rel.split("/")), "rb") as fh:
            raw = fh.read()
        src["raw"][key] = raw
        text = raw.decode("utf-8")
        src["text"][key] = text
        if key in JSON_KEYS:
            src["json"][key] = json.loads(text[1:] if text.startswith("﻿") else text)
    with open(paper_path, "rb") as fh:
        src["raw"]["paper"] = fh.read()
    src["text"]["paper"] = src["raw"]["paper"].decode("utf-8")
    return src


class Checks:
    def __init__(self):
        self.rows = []
        self.notes = []

    def add(self, cid, ok, what, found):
        self.rows.append((cid, "PASS" if ok else "FAIL", what, found))


def quad_isolates_one_root(poly, interval):
    """Exact: for a quadratic (c2 != 0) and a < b, p(a) * p(b) < 0 (strict) means exactly one root in the open
    interval (a, b), and neither end is a root."""
    a, b = F(interval[0]), F(interval[1])
    pa, pb = peval(poly, a), peval(poly, b)
    return len(poly) == 3 and a < b and F(poly[2]) != 0 and pa * pb < 0, (pa, pb)


def _num(x):
    """A rational in the paper's notation: Unicode minus, a/b."""
    v = F(x)
    return ("−" if v < 0 else "") + str(abs(v))


def _poly(coeffs):
    """c0 + c1 theta + c2 theta^2 in the paper's notation, highest power first, e.g. θ² + (3/2)θ + 600/1489."""
    out = []
    for power, sym in ((2, "θ²"), (1, "θ"), (0, "")):
        v = F(coeffs[power])
        if v == 0:
            continue
        a = abs(v)
        if sym and a == 1:
            body = sym
        elif sym and a.denominator != 1:
            body = "(%s)%s" % (a, sym)
        else:
            body = "%s%s" % (a, sym)
        out.append(("−" if v < 0 else "+", body))
    text = ("−" if out[0][0] == "−" else "") + out[0][1]
    for sign, body in out[1:]:
        text += " %s %s" % (sign, body)
    return text


def _jtype(t):
    """J2+3J1 -> J₂⊕3J₁ ; 2J2+2J1 -> 2J₂⊕2J₁."""
    sub = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
    parts = []
    for p in t.split("+"):
        i = p.index("J")
        parts.append(p[:i] + "J" + p[i + 1:].translate(sub))
    return "⊕".join(parts)


def render_rows(disp, ctx=None):
    """The Appendix A row cells (label and data) rendered from DISPLAYED, in the paper's notation."""
    ctx = ctx or CONTEXT
    w1, w2, nd = disp["W1"], disp["W2"], disp["NODE"]
    ranks = lambda r: ", ".join(str(x) for x in r)
    taus = [F(t) for t in nd["taus"]]
    tau_txt = ("±%s" % abs(taus[0])) if len(taus) == 2 and taus[0] == -taus[1] else ", ".join(_num(t) for t in taus)
    return {
        "W1": "| 1 (+r, w = %s) | τ = %s; θ ∈ [%s, %s], root of %s; m_Q = %d; ranks %s; %s |" % (
            w1["w"], _num(w1["tau"]), _num(w1["interval"][0]), _num(w1["interval"][1]), _poly(w1["poly"]),
            w1["m_Q"], ranks(w1["ranks"]), _jtype(w1["type"])),
        "W2": "| 2 (+r, b₂ = %s, line 1) | θ root of %s in [%s, %s]; generic ranks %s, …; E ∩ (−1, 1) = ∅ |" % (
            ctx["W2_b2"], _poly(w2["poly"]), _num(w2["interval"][0]), _num(w2["interval"][1]),
            ranks(w2["ranks_prefix"])),
        "NODE": "| m_Q = %d node (§8.2) | τ = %s, θ = %s; ranks %s; %s |" % (
            nd["m_Q"], tau_txt, _num(nd["theta"]), ranks(nd["ranks"]), _jtype(nd["type"])),
    }


def appendix_a(text):
    t = text.replace("\r\n", "\n")
    i = t.find("\n## Appendix A.")
    j = t.find("\n## Appendix B.")
    return t[i:j] if 0 <= i < j else ""


# ---------------------------------------------------------------------------------------------------------------
def check_all(disp, src, paper=PAPER, pinned=PINNED_CANON):
    c = Checks()
    J = src["json"]
    l5, res, E2, N, g4d = J["l5"], J["result"], J["E2"], J["N"], J["g4d"]

    # ---------- the paper itself ----------
    ph = hashlib.sha256(lf(src["raw"]["paper"])).hexdigest()
    c.add("PAPER-sha", ph == paper["sha256"], "draft v0.7 SHA-256 (CRLF read as LF) is the accepted text's", ph)
    appa = appendix_a(src["text"]["paper"])
    rows = render_rows(disp)
    for row in ("W1", "W2", "NODE"):
        c.add("PAPER-%s" % row, rows[row] in appa,
              "Appendix A contains the row text rendered from DISPLAYED[%s]" % row,
              rows[row] if rows[row] in appa else "NOT IN APPENDIX A: " + rows[row])
    shas = [disp["W1"]["sha256_l5"], disp["W1"]["sha256_result"], disp["W2"]["sha256_E2"], disp["W2"]["sha256_N"]]
    c.add("PAPER-shas", all(("`%s`" % s) in appa for s in shas),
          "Appendix A shows the four SHA-256 values that DISPLAYED transcribes",
          "%d of 4 found" % sum(("`%s`" % s) in appa for s in shas))

    # ---------- Witness 1 ----------
    d = disp["W1"]
    c.add("W1-w", F(l5.get("w")) == F(d["w"]) and F(res.get("w_expected")) == F(d["w"])
          and F(res.get("w_readback")) == F(d["w"]) and res.get("mu") == "sqrt(%s)" % d["w"],
          "w = mu^2 = %s (l5.w, result.w_expected, result.w_readback, result.mu)" % d["w"],
          show([l5.get("w"), res.get("w_expected"), res.get("w_readback"), res.get("mu")]))
    match = [e for e in l5.get("rational_candidates", [])
             if F(e["tau"]) == F(d["tau"]) and fr_list(e["interval"]) == fr_list(d["interval"])]
    ok = len(match) == 1
    e = match[0] if ok else {}
    c.add("W1-row", ok, "exactly one l5.rational_candidates entry with tau = %s and interval [%s, %s]"
          % (d["tau"], d["interval"][0], d["interval"][1]), "%d found" % len(match))
    c.add("W1-poly", ok and fr_list(e["p"]) == fr_list(d["poly"]),
          "its polynomial p = %s (ascending)" % show(d["poly"]), show(e.get("p")))
    c.add("W1-mQ", ok and e.get("m_Q") == d["m_Q"], "m_Q = %d" % d["m_Q"], show(e.get("m_Q")))
    c.add("W1-ranks", ok and e.get("ranks") == d["ranks"], "ranks = %s" % show(d["ranks"]), show(e.get("ranks")))
    c.add("W1-type", ok and e.get("type") == d["type"] and e.get("L3") == d["type"] and e.get("valid") is True
          and e.get("c_zero") is False,
          "type = L3 = %s, valid, c_zero false" % d["type"],
          show({k: e.get(k) for k in ("type", "L3", "valid", "c_zero")}))
    iso, (pa, pb) = quad_isolates_one_root(d["poly"], d["interval"])
    c.add("W1-root", iso, "p(a) * p(b) < 0 strictly: exactly one root of the displayed quadratic inside (a, b)",
          "p(a)=%s, p(b)=%s" % (pa, pb))
    t0_l5 = [x for x in l5.get("rational_candidates", []) if F(x["tau"]) == F(d["tau"])]
    t0_res = [x for x in res.get("rational_candidate_points", []) if F(x["tau"]) == F(d["tau"])]
    proj = lambda x: show({k: x.get(k) for k in ("L3", "m_Q", "tau", "type", "valid")})
    c.add("W1-summary", len(t0_l5) == EXPECTED["W1_tau0_rows"] and len(t0_res) == len(t0_l5)
          and [proj(x) for x in t0_res] == [proj(x) for x in t0_l5]
          and res.get("label") == "EXACT-GEN" and res.get("status") == "COMPLETE",
          "result.rational_candidate_points at tau = 0 equals l5 row for row (%d rows, the witness among them); "
          "label EXACT-GEN; status COMPLETE" % EXPECTED["W1_tau0_rows"],
          "l5 rows %d, result rows %d; label=%s; status=%s" % (len(t0_l5), len(t0_res), res.get("label"),
                                                                res.get("status")))
    g = [x for x in g4d.get("entries", [])
         if F(x["tau"]) == F(d["tau"]) and fr_list(x["interval"]) == fr_list(d["interval"])]
    gx = g[0] if len(g) == 1 else {}
    c.add("W1-G4d", len(g) == 1 and fr_list(gx.get("p", [])) == fr_list(d["poly"]) and gx.get("ok") is True
          and gx.get("ranks_N") == d["ranks"] and gx.get("ranks_recorded") == d["ranks"]
          and gx.get("type_N") == d["type"] and gx.get("type_recorded") == d["type"]
          and gx.get("m_Q_recorded") == d["m_Q"] and gx.get("interval_isolates_one_root") is True,
          "second source: Stage 3/4 run-2 G4-d record for S1_wit has the same entry (route N ranks and type)",
          show({"n": len(g), "ok": gx.get("ok"), "ranks_N": gx.get("ranks_N"), "type_N": gx.get("type_N")}))
    c.add("W1-b2", g4d.get("point") == "S1_wit" and F(g4d.get("b2")) == F(CONTEXT["W1_b2"])
          and F(g4d.get("w")) == F(d["w"]) and F(g4d.get("m2")) == F(CONTEXT["m2"]),
          "context: G4-d record states point S1_wit, b2 = %s, m2 = %s, w = %s" % (CONTEXT["W1_b2"], CONTEXT["m2"], d["w"]),
          show({k: g4d.get(k) for k in ("point", "b2", "m2", "w")}))

    # ---------- Witness 2 ----------
    d = disp["W2"]
    for route, L in (("E2", E2), ("N", N)):
        fld = L.get("field", {})
        c.add("W2-%s-line" % route, L.get("line") == 1 and L.get("route") == route and L.get("mut") is None,
              "line 1, route %s, not a mutant" % route, show({k: L.get(k) for k in ("line", "route", "mut")}))
        c.add("W2-%s-poly" % route, fr_list(fld.get("minpoly_c0_c1_c2", [])) == fr_list(d["poly"])
              and fld.get("irreducible_over_Q") is True,
              "theta minimal polynomial = %s (ascending), irreducible over Q" % show(d["poly"]),
              show([fld.get("minpoly_c0_c1_c2"), fld.get("irreducible_over_Q")]))
        c.add("W2-%s-interval" % route, fr_list(fld.get("interval", [])) == fr_list(d["interval"])
              and fld.get("interval_isolates_one_root") is True,
              "isolating interval = [%s, %s]" % tuple(d["interval"]),
              show([fld.get("interval"), fld.get("interval_isolates_one_root")]))
        grs = L.get("generic_rank_sequence", [])
        c.add("W2-%s-ranks" % route, grs[:len(d["ranks_prefix"])] == d["ranks_prefix"]
              and L.get("generic_type") == "J2+3J1" and L.get("m_gen") == 1,
              "generic ranks begin %s; generic type J2+3J1; m_gen = 1" % show(d["ranks_prefix"]),
              show({"ranks": grs, "type": L.get("generic_type"), "m_gen": L.get("m_gen")}))
        ents = L.get("E", [])
        roots = [x.get("root", [None, None]) for x in ents]
        exact = all(r[0] == "exact" for r in roots)
        got = sorted(F(r[1]) for r in roots) if exact else None
        inside = [str(v) for v in (got or []) if -1 < v < 1]
        recs_ok = all(x.get("admissible") is False and x.get("embedding_confirmed") is True
                      and x.get("smith_eq_direct") is True
                      and x.get("rank_sequence_direct") == x.get("rank_sequence_smith") for x in ents)
        c.add("W2-%s-E" % route, exact and got == fr_list(EXPECTED["W2_E_roots"]) and not inside and recs_ok
              and L.get("extraneous_norm_roots") == [],
              "E = {-1, 1} exactly (exact roots, not admissible, embedding confirmed, Smith = direct), so "
              "E intersect (-1, 1) is empty; no extraneous norm roots",
              show({"roots": [r[1] for r in roots], "inside": inside, "records_ok": recs_ok,
                    "extraneous": L.get("extraneous_norm_roots")}))
        ep = L.get("endpoints", {})
        c.add("W2-%s-endpoints" % route, sorted(ep.keys(), key=F) == EXPECTED["W2_endpoints"]
              and all(v.get("smith_eq_direct") is True for v in ep.values()),
              "endpoint records for tau = -1 and 1 present, Smith = direct (chart edge; no classification claimed)",
              show(sorted(ep.keys())))
    diffs = [k for k in EXPECTED["W2_agree_keys"] if k not in E2 or k not in N or E2[k] != N[k]]
    c.add("W2-agree", not diffs, "routes E2 and N agree on each of: %s" % ", ".join(EXPECTED["W2_agree_keys"]),
          "all agree" if not diffs else "differ: " + ", ".join(diffs))
    iso, (pa, pb) = quad_isolates_one_root(d["poly"], d["interval"])
    c.add("W2-root", iso, "p(a) * p(b) < 0 strictly: exactly one root of the displayed quadratic inside (a, b)",
          "p(a)=%s, p(b)=%s" % (pa, pb))
    ln = [x for x in J["lines"] if x.get("k") == 1]
    lx = ln[0] if len(ln) == 1 else {}
    c.add("W2-lines", len(ln) == 1 and fr_list(lx.get("coeffs", [])) == fr_list(d["poly"])
          and [F(lx.get("lo", "0")), F(lx.get("hi", "0"))] == fr_list(d["interval"]),
          "lines.json line k = 1 has the same polynomial and interval", show([lx.get("coeffs"), lx.get("lo"),
                                                                               lx.get("hi")]))
    pts = [J["route_E2"].get("point", {}), J["route_N"].get("point", {})]
    c.add("W2-b2", all(F(p.get("b2", "-1")) == F(CONTEXT["W2_b2"]) and F(p.get("w", "-1")) == F(CONTEXT["W2_w"])
                       and F(p.get("m2", "-1")) == F(CONTEXT["m2"]) for p in pts),
          "context: route_E2.json and route_N.json state b2 = %s, m2 = %s, w = %s"
          % (CONTEXT["W2_b2"], CONTEXT["m2"], CONTEXT["W2_w"]), show(pts))

    # ---------- m_Q = 2 node ----------
    d = disp["NODE"]
    rat = [(i, x) for i, x in enumerate(res.get("mQ_ge2", [])) if x.get("kind") == "rational tau*"]
    c.add("NODE-count", len(rat) == len(d["taus"]),
          "result.mQ_ge2 has exactly %d rational tau* entries" % len(d["taus"]), "%d" % len(rat))
    theta_p = ["0", "1"]   # the recorded linear p(theta) = theta for the displayed theta = 0 (a literal, no arithmetic)
    for tau in d["taus"]:
        ent = [(i, x) for i, x in rat if len(x.get("factor_full", [])) == 2
               and -F(x["factor_full"][0]) / F(x["factor_full"][1]) == F(tau)]
        i, x = ent[0] if len(ent) == 1 else (None, {})
        p = x.get("points") or [{}]
        q = p[0] if len(p) == 1 else {}
        c.add("NODE-%s-factor" % tau, len(ent) == 1 and x.get("status") == "SETTLED" and x.get("real_points") == 1
              and x.get("excluded_d0") == 0,
              "result.mQ_ge2 entry with linear factor whose root is tau = %s: SETTLED, one real point" % tau,
              show({"index": i, "factor": x.get("factor_full"), "status": x.get("status"),
                    "real_points": x.get("real_points")}))
        c.add("NODE-%s-point" % tau, F(q.get("tau", "99")) == F(tau) and fr_list(q.get("p", [])) == fr_list(theta_p)
              and fr_list(q.get("interval", [])) == [F(d["theta"]), F(d["theta"])]
              and q.get("m_Q") == d["m_Q"] and q.get("ranks") == d["ranks"] and q.get("type") == d["type"]
              and q.get("L3b") == d["type"] and q.get("d0_nonzero") is True and q.get("valid") is True
              and q.get("slice_theta_zero") is (F(d["theta"]) == 0),
              "its point: theta = %s exactly, m_Q = %d, ranks %s, %s (= L3b), d0 != 0, on the slice"
              % (d["theta"], d["m_Q"], show(d["ranks"]), d["type"]),
              show({k: q.get(k) for k in ("p", "interval", "m_Q", "ranks", "type", "L3b")}))
        lr = [y for y in l5.get("rational_candidates", []) if F(y["tau"]) == F(tau)
              and fr_list(y["interval"]) == [F(d["theta"]), F(d["theta"])]]
        ly = lr[0] if len(lr) == 1 else {}
        c.add("NODE-%s-l5" % tau, len(lr) == 1 and ly.get("m_Q") == d["m_Q"] and ly.get("ranks") == d["ranks"]
              and ly.get("type") == d["type"] and ly.get("L3") == d["type"] and ly.get("valid") is True,
              "l5.rational_candidates has the same point (tau = %s, theta = %s)" % (tau, d["theta"]),
              show({"n": len(lr), "ranks": ly.get("ranks"), "type": ly.get("type")}))
        gg = [(k, y) for k, y in enumerate(g4d.get("entries", [])) if F(y["tau"]) == F(tau)
              and fr_list(y["interval"]) == [F(d["theta"]), F(d["theta"])]]
        k, y = gg[0] if len(gg) == 1 else (None, {})
        erc = y.get("exact_root_checks", {})
        c.add("NODE-%s-G4d" % tau, len(gg) == 1 and y.get("ok") is True and y.get("ranks_N") == d["ranks"]
              and y.get("ranks_recorded") == d["ranks"] and y.get("type_N") == d["type"]
              and y.get("type_recorded") == d["type"] and y.get("m_Q_recorded") == d["m_Q"]
              and fr_list(y.get("p", [])) == fr_list(theta_p)
              and sorted(erc.keys()) == sorted(EXPECTED["G4D_exact_keys"]) and all(v is True for v in erc.values()),
              "second source: G4-d entry at tau = %s, theta = %s: route N ranks and type, and exactly the checks %s, "
              "all true" % (tau, d["theta"], ", ".join(EXPECTED["G4D_exact_keys"])),
              show({"index": k, "ok": y.get("ok"), "ranks_N": y.get("ranks_N"), "type_N": y.get("type_N"),
                    "exact_root_checks": erc}))
    c.add("G4d-pass", g4d.get("pass") is True and g4d.get("fails") == [] and g4d.get("n_entries") == len(
          g4d.get("entries", [])), "G4-d record for S1_wit: pass, no fails, entry count consistent",
          show({k: g4d.get(k) for k in ("pass", "fails", "n_entries")}))

    # ---------- source identity: raw SHA-256 (displayed), manifests, canonical digests (pinned) ----------
    raw = src["raw"]
    for k, dk in (("l5", ("W1", "sha256_l5")), ("result", ("W1", "sha256_result")),
                  ("E2", ("W2", "sha256_E2")), ("N", ("W2", "sha256_N"))):
        want = disp[dk[0]][dk[1]]
        h_raw = hashlib.sha256(raw[k]).hexdigest()
        h_lf = hashlib.sha256(lf(raw[k])).hexdigest()
        c.add("SHA-%s" % k, h_raw == want or h_lf == want,
              "SHA-256 of %s equals the displayed value (bytes as read, or with CRLF read as LF)" % SRC[k][1],
              want if want in (h_raw, h_lf) else "%s (as read); %s (CRLF read as LF)" % (h_raw, h_lf))
        if h_raw != h_lf:
            c.notes.append("%s was read with CRLF line endings; its SHA-256 was taken with CRLF read as LF"
                           % SRC[k][1])
    sums = {}
    for line in src["text"]["cert_sums"].splitlines():
        parts = line.strip().split()
        if len(parts) == 2:
            sums[parts[1].lstrip("*")] = parts[0].lower()
    for k in ("l5", "result"):
        rel = SRC[k][1][len("P3_phase1/"):]
        c.add("SUMS-%s" % k, sums.get(rel) == disp["W1"]["sha256_" + k],
              "certificates repo P3_phase1/SHA256SUMS lists the displayed value for %s" % rel, show(sums.get(rel)))
    s2m = J["s2_manifest"].get("outputs", {})
    for k, key in (("E2", "sha256_E2"), ("N", "sha256_N")):
        c.add("SUMS-%s" % k, s2m.get(SRC[k][1]) == disp["W2"][key],
              "Stage 2 manifest_output.json lists the displayed value for %s" % SRC[k][1], show(s2m.get(SRC[k][1])))
    r2m = J["run2_manifest"].get("outputs", {})
    h_g = hashlib.sha256(raw["g4d"]).hexdigest()
    h_g_lf = hashlib.sha256(lf(raw["g4d"])).hexdigest()
    c.add("SUMS-g4d", r2m.get(SRC["g4d"][1]) in (h_g, h_g_lf),
          "run-2 manifest_output.json lists this file's SHA-256 for %s" % SRC["g4d"][1], show(r2m.get(SRC["g4d"][1])))
    for k in DIGEST_KEYS:
        h = canon_digest_text(src["text"][k])
        c.add("CANON-%s" % k, h == pinned[k], "gen43-canon/1 digest of %s equals the pinned value" % SRC[k][1], h)
    return c


# ---------------------------------------------------------------------------------------------------------------
def reorder(o):
    """Reverse the key order of every JSON object (same content)."""
    if isinstance(o, dict):
        return {k: reorder(o[k]) for k in reversed(list(o.keys()))}
    if isinstance(o, list):
        return [reorder(v) for v in o]
    return o


def self_test(src):
    out = []
    # (a) gen43-canon/1: invariance and sensitivity, on every cited file.
    for k in DIGEST_KEYS:
        t = src["text"][k]
        ref = canon_digest_text(t)
        lf_t = t.replace("\r\n", "\n")
        obj = json.loads(lf_t)
        variants = {
            "CRLF": lf_t.replace("\n", "\r\n"),
            "indent": json.dumps(obj, indent=4),
            "key order": json.dumps(reorder(obj), indent=1),
            "BOM": "﻿" + lf_t,
        }
        for name, v in variants.items():
            out.append(("CANON-%s same under %s" % (k, name), canon_digest_text(v) == ref))
        changed = copy.deepcopy(obj)
        changed["__mutant__"] = 1
        out.append(("CANON-%s changes when content changes" % k, canon_digest_text(json.dumps(changed)) != ref))
    # (b) the strict root test, on a polynomial with a root at an end of the interval.
    out.append(("ROOT end-point root x(x - 1) on [0, 1] rejected", not quad_isolates_one_root(["0", "-1", "1"],
                                                                                              ["0", "1"])[0]))
    out.append(("ROOT reversed interval rejected", not quad_isolates_one_root(DISPLAYED["W1"]["poly"], ["-1", "-2"])[0]))

    # (c) mutants: each must make its named check FAIL.
    def setd(path, val):
        def f(d, s, p):
            o = d
            for key in path[:-1]:
                o = o[key]
            o[path[-1]] = val
        return f

    def src_edit(fn):
        return lambda d, s, p: fn(s["json"])

    def paper_edit(old, new):
        def f(d, s, p):
            s["text"]["paper"] = s["text"]["paper"].replace(old, new, 1)
        return f

    def node_pt(sj, i):
        return [x for x in sj["result"]["mQ_ge2"] if x.get("kind") == "rational tau*"][i]["points"][0]

    def g4d_node(sj):
        return [y for y in sj["g4d"]["entries"] if y["interval"] == ["0", "0"]][0]

    mutants = [
        ("M1 displayed W1 ranks 12,8,7,6", setd(["W1", "ranks"], [12, 8, 7, 6]), "W1-ranks"),
        ("M2 displayed W1 poly c0 600/1498", setd(["W1", "poly"], ["600/1498", "3/2", "1"]), "W1-poly"),
        ("M3 displayed W1 interval [-1, 0]", setd(["W1", "interval"], ["-1", "0"]), "W1-row"),
        ("M4 displayed W1 w 823/47649", setd(["W1", "w"], "823/47649"), "W1-w"),
        ("M5 displayed W2 poly c1 4476", setd(["W2", "poly"], ["-1778", "4476", "2978"]), "W2-E2-poly"),
        ("M6 displayed W2 interval hi -14966/8192", setd(["W2", "interval"], ["-59865/32768", "-14966/8192"]),
         "W2-N-interval"),
        ("M7 displayed W2 coefficients swapped", setd(["W2", "poly"], ["2978", "4467", "-1778"]), "W2-N-poly"),
        ("M8 displayed NODE ranks 12,8,6,5", setd(["NODE", "ranks"], [12, 8, 6, 5]), "NODE-1/10-point"),
        ("M9 displayed NODE theta 1/10", setd(["NODE", "theta"], "1/10"), "NODE--1/10-point"),
        ("M10 displayed W1 SHA one digit", setd(["W1", "sha256_l5"], "55" + DISPLAYED["W1"]["sha256_l5"][2:]),
         "SHA-l5"),
        ("M11 source N: extra E root 1/2", src_edit(lambda j: j["N"]["E"].append(
            dict(j["N"]["E"][0], root=["exact", "1/2"]))), "W2-N-E"),
        ("M12 source E2: generic rank 4th entry 6", src_edit(
            lambda j: j["E2"]["generic_rank_sequence"].__setitem__(3, 6)), "W2-E2-ranks"),
        ("M13 source E2: generic ranks differ from N after position 4", src_edit(
            lambda j: j["E2"]["generic_rank_sequence"].__setitem__(8, 6)), "W2-agree"),
        ("M14 source N: one endpoint record changed", src_edit(
            lambda j: j["N"]["endpoints"]["1"].__setitem__("type", "J2+3J1")), "W2-agree"),
        ("M15 source E2: d0_on_line changed", src_edit(
            lambda j: j["E2"]["d0_on_line"].__setitem__(2, "1")), "W2-agree"),
        ("M16 source E2: E emptied", src_edit(lambda j: j["E2"].__setitem__("E", [])), "W2-E2-E"),
        ("M17 source N: E root -1 marked admissible", src_edit(
            lambda j: j["N"]["E"][1].__setitem__("admissible", True)), "W2-N-E"),
        ("M18 source g4d: exact-root key replaced (still 4 true values)", src_edit(
            lambda j: g4d_node(j)["exact_root_checks"].update(
                {"other_check": g4d_node(j)["exact_root_checks"].pop("p_linear")})), "NODE--1/10-G4d"),
        ("M19 source g4d: node type_N changed", src_edit(
            lambda j: g4d_node(j).__setitem__("type_N", "J2+3J1")), "NODE--1/10-G4d"),
        ("M20 source result: node ranks 12,8,6,5", src_edit(
            lambda j: node_pt(j, 0).__setitem__("ranks", [12, 8, 6, 5])), "NODE-1/10-point"),
        ("M21 source result: tau = 0 summary row duplicated", src_edit(
            lambda j: j["result"]["rational_candidate_points"].append(
                j["result"]["rational_candidate_points"][0])), "W1-summary"),
        ("M22 source result: tau = 0 summary row type changed", src_edit(
            lambda j: j["result"]["rational_candidate_points"][1].__setitem__("type", "5J1")), "W1-summary"),
        ("M23 source l5: content changed (seconds), canonical digest must differ", src_edit(
            lambda j: j["l5"].__setitem__("seconds", 20.2)), "CANON-l5"),
        ("M24 paper: Appendix A W1 row altered (600/1489 -> 600/1498)", paper_edit(
            render_rows(DISPLAYED)["W1"], render_rows(DISPLAYED)["W1"].replace("600/1489", "600/1498")),
         "PAPER-W1"),
        ("M25 paper: E2 SHA-256 cell altered", paper_edit(
            "`250bc870", "`250bc871"), "PAPER-shas"),
        ("M26 source N: E root 1 embedding not confirmed", src_edit(
            lambda j: j["N"]["E"][0].__setitem__("embedding_confirmed", False)), "W2-N-E"),
        ("M27 source E2: E root -1 Smith ranks differ from direct", src_edit(
            lambda j: j["E2"]["E"][1].__setitem__("rank_sequence_smith", [12, 8] + [7] * 11)), "W2-E2-E"),
        ("M28 source N: endpoint record for tau = 1 deleted", src_edit(
            lambda j: j["N"]["endpoints"].pop("1")), "W2-N-endpoints"),
        ("M29 displayed W2 ranks prefix 12,8,7,6 (paper row unchanged)", setd(["W2", "ranks_prefix"], [12, 8, 7, 6]),
         "PAPER-W2"),
        ("M30 displayed NODE type 2J2+2J1 -> J2+3J1 (paper row unchanged)", setd(["NODE", "type"], "J2+3J1"),
         "PAPER-NODE"),
        ("M31 displayed W1 w 823/47649 (paper row unchanged)", setd(["W1", "w"], "823/47649"), "PAPER-W1"),
        ("M32 source N: generic_type key removed (W2-agree needs it in both routes)", src_edit(
            lambda j: j["N"].pop("generic_type")), "W2-agree"),
    ]
    for name, mutate, cid in mutants:
        d, s = copy.deepcopy(DISPLAYED), copy.deepcopy(src)
        mutate(d, s, None)
        if cid == "CANON-l5":   # the mutant changes parsed content; re-serialise it as the file text
            s["text"]["l5"] = json.dumps(s["json"]["l5"], indent=1)
        rows = {r[0]: r[1] for r in check_all(d, s).rows}
        out.append(("%s -> %s FAILS" % (name, cid), rows.get(cid) == "FAIL"))
    # (d) the unmutated inputs must pass every check (no check fails by construction).
    out.append(("baseline: unmutated inputs pass", all(r[1] == "PASS" for r in check_all(DISPLAYED, src).rows)))
    return out


def main(argv=None):
    if sys.version_info < (3, 8):
        sys.stderr.write("Python 3.8 or later is required\n")
        return 2
    ap = argparse.ArgumentParser(description=VERSION)
    ap.add_argument("--paper", required=True)
    ap.add_argument("--cert", required=True)
    ap.add_argument("--s2", required=True)
    ap.add_argument("--run2", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    src = load({"cert": a.cert, "s2": a.s2, "run2": a.run2}, a.paper)
    checks = check_all(DISPLAYED, src)
    st = self_test(src)

    lines = [VERSION, "Checks Paper 3 draft v0.7, Appendix A, against its source files.", ""]
    for cid, status, what, found in checks.rows:
        lines.append("%s  %-18s %s" % (status, cid, what))
        lines.append("      found: %s" % found)
    lines += ["", "Canonical-content digests (gen43-canon/1) of the cited source files:"]
    for k in DIGEST_KEYS:
        lines.append("%s  %s" % (canon_digest_text(src["text"][k]), SRC[k][1]))
    lines += ["", "Self-test (gen43-canon/1 invariance and sensitivity; strict root test; planted errors must be "
                  "detected by the named check):"]
    for name, ok in st:
        lines.append("%s  %s" % ("PASS" if ok else "FAIL", name))
    n_fail = sum(1 for r in checks.rows if r[1] == "FAIL") + sum(1 for _, ok in st if not ok)
    verdict = "ALL PASS" if n_fail == 0 else "%d FAILED" % n_fail
    lines += ["", "Checks: %d; self-test items: %d; result: %s" % (len(checks.rows), len(st), verdict)]
    body = ("\n".join(lines) + "\n").encode("utf-8")
    full = body + ("REPORT DIGEST (SHA-256 of the UTF-8 bytes of all lines above, LF endings): %s\n"
                   % hashlib.sha256(body).hexdigest()).encode("utf-8")
    for n in checks.notes:   # outside the digest: they depend on how the files were extracted
        full += ("NOTE (not in the digest): %s\n" % n).encode("utf-8")
    sys.stdout.flush()
    sys.stdout.buffer.write(full)
    sys.stdout.buffer.flush()
    if a.out:
        with open(a.out, "wb") as fh:
            fh.write(full)
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

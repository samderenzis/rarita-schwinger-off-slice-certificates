"""Planted-bug check for Stage A (supplementary; not a mathematical proof).

Stage B B1: two mutant patterns were updated to the B1 code (input_hashes check moved to _bind_inputs;
manifest-name regex uses fullmatch). The mutations have the same effect as before.

Copies gen43_trackb/ into a temporary folder, plants one known bug at a time, runs the
selftest, and reports whether the suite caught it.  Usage, from the folder containing
gen43_trackb/ and tools/:      python tools/planted_bug_check.py
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(os.path.dirname(HERE), "gen43_trackb")

MUTANTS = [
 ("K-EX ignores K-Y", "mv/krawczyk.py", 'out["K-EX"] = {"verdict": "CERTIFIED" if (ky and incl)', 'out["K-EX"] = {"verdict": "CERTIFIED" if (incl)'),
 ("K-UN ignores beta", "mv/krawczyk.py", '"CERTIFIED" if (ky and beta < 1)', '"CERTIFIED" if (ky)'),
 ("K-RG ignores beta", "mv/krawczyk.py", 'out["K-RG"] = {"verdict": "CERTIFIED" if beta < 1', 'out["K-RG"] = {"verdict": "CERTIFIED" if True'),
 ("containment trusts generator endpoints", "mv/verifier.py", '    if st == FAILED:\n        raise Verdict("REFUTED", "CONTAINMENT FAILED", info)', '    st = CONTAINED'),
 ("modular cert accepts any degree set", "mv/irreducible.py", '    if allowed == {0, n}:', '    if True:'),
 ("lowdeg skips rational-root search", "mv/irreducible.py", '                if P.ev(q, Fraction(sg * r, s)) == 0:', '                if False:'),
 ("biquadratic skips non-square test", "mv/irreducible.py", '        if is_rational_square(v):', '        if False:'),
 ("QSQRT accepts d = 1", "mv/qsqrt.py", '    if d <= 1:', '    if d <= 0:'),
 ("QSQRT normalize ignores squares", "mv/qsqrt.py", '    if d == 1:\n        return ("QQ", factor)', '    if False:\n        return ("QQ", factor)'),
 ("M0 skips the trust anchor comparison", "m0_provenance.py", '    if got != anchor_digest:', '    if False:'),
 ("M0 accepts anchor inside bundle", "m0_provenance.py", '        if _inside(anchor_file, bundle_dir):', '        if False:'),
 ("M0 ignores per-file mismatch", "m0_provenance.py", '        ok &= st == "MATCH"', '        ok &= True'),
 ("Sturm count off by one", "mv/poly.py", '    return variations(seq, a) - variations(seq, b)', '    return variations(seq, a) - variations(seq, b) + 1'),
 ("crossing uniqueness ignores derivative", "mv/verifier.py", '"C-UN": {"verdict": "CERTIFIED" if ds else', '"C-UN": {"verdict": "CERTIFIED" if True else'),
 ("crossing existence ignores endpoint signs", "mv/verifier.py", '"C-EX": {"verdict": "CERTIFIED" if e0 and e1 and e0 == -e1 else', '"C-EX": {"verdict": "CERTIFIED" if True else'),
 ("tiling ignores gaps", "mv/boxcheck.py", '    if sum(vol(lf) for lf in leaves) != vol(rect):', '    if False:'),
 ("tiling ignores overlaps", "mv/boxcheck.py", '                return False, f"leaves {i} and {j} overlap"', '                pass'),
 ("AEVAL keeps wrong factor on split", "mv/aeval.py", '        if self._theta_is_root_of(g):', '        if not self._theta_is_root_of(g):'),
 ("Bernstein accepts min >= -1/10", "mv/boxcheck.py", '        if (mn > 0) if strict else (mn >= 0):', '        if (mn > -Fraction(1,10)):'),
 ("rational containment ignores den sign", "mv/boxcheck.py", '    if den_sign == -1:\n        N, D = -N, -D', '    if False:\n        N, D = -N, -D'),
 ("dependency rule ignored", "mv/verifier.py", '            for dep in deps[k]:', '            for dep in []:'),
 ("generator interval check skipped", "mv/aeval.py", '    if ae.sign(P.sub(P.norm(h), (a_i,))) <= 0 or ae.sign(P.sub((b_i,), P.norm(h))) <= 0:', '    if False:'),
 ("q_slice branch check skipped", "mv/verifier.py", '        ok = fac > 0 and fac * fac * d == target', '        ok = fac * fac * d == target'),
 ("float accepted", "canon.py", '        raise CanonError(f"float not allowed at {path}")', '        return'),
 # ---- R1: put each corrected defect back ----
 ("R1 F1: empty claims list allowed", "mv/verifier.py", '        if not isinstance(claims, list) or not claims:', '        if not isinstance(claims, list):'),
 ("R1 F1: unknown sub-claims allowed", "mv/verifier.py", '        if any(not isinstance(k, str) or k not in KRAWCZYK_VOCAB for k in claims):', '        if False:'),
 ("R1 F1: duplicate sub-claims allowed", "mv/verifier.py", '        if len(set(claims)) != len(claims):\n            raise Verdict("ERROR", "duplicate Krawczyk sub-claim")', '        if False:\n            raise Verdict("ERROR", "duplicate Krawczyk sub-claim")'),
 ("R1 F2: duplicate ids not detected", "mv/verifier.py", '    dup = {k for ks in folded.values() if len(ks) > 1 for k in ks}', '    dup = set()'),
 ("R1 F2: case-sensitive duplicate check", "mv/verifier.py", '            folded.setdefault(x.casefold(), []).append(k)', '            folded.setdefault(x, []).append(k)'),
 ("R1 F2: invalid ids accepted", "mv/verifier.py", '    valid = [isinstance(x, str) and bool(CLAIM_ID_RE.match(x)) for x in ids]', '    valid = [isinstance(x, str) for x in ids]'),
 ("R1 D3: dependencies not transitive", "mv/verifier.py", '                dv, _ = resolve(jj)  # acyclic here: k is not in a cycle', '                dv = raw[jj]["verdict"]'),
 ("R1 D4: cycles not rejected", "mv/verifier.py", '            if len(comp) > 1 or v in edges[v]:', '            if False:'),
 ("R1 D5: ragged matrices accepted", "mv/verifier.py", '    if w == 0 or any(len(r) != w for r in M):', '    if w == 0:'),
 ("R1 D7: negative indices accepted", "mv/verifier.py", '    rows = [_int(i, "row index", 0, nr - 1) for i in rows]', '    rows = [i for i in rows]'),
 ("R1 D8: bool exponents accepted", "mv/mpoly.py", '            if not isinstance(e, list) or any(isinstance(x, bool) or not isinstance(x, int) for x in e):', '            if False:'),
 ("R1 D9: unknown inequality bound accepted", "mv/verifier.py", '        if not isinstance(q, dict) or q.get("bound") not in ("lo", "hi") or q.get("op") not in ops:  # R1 D9', '        if False:'),
 ("R1: unknown sign string accepted", "mv/verifier.py", '    if sign not in (">=0", ">0", "<=0", "<0"):', '    if False:'),
 ("R1 D12: depth cap removed", "mv/verifier.py", 'MAX_DEPTH_CAP = 24', 'MAX_DEPTH_CAP = 10 ** 9'),
 ("R1 M0: duplicate manifest entries accepted", "m0_provenance.py", '        if key in seen:', '        if False:'),
 ("R1 M0: drive/absolute names accepted", "m0_provenance.py", '        if (os.path.isabs(name) or name.startswith(("/", "\\\\")) or ":" in name', '        if (False'),
 ("R2 F3: empty generator list allowed", "mv/verifier.py", '    gens = _nonempty_list(c["objects"].get("generators"), "generators")  # R2 F3: no vacuous certification', '    gens = c["objects"].get("generators") or []'),
 ("R2 F3: extra interval entries ignored", "mv/verifier.py", '    if not isinstance(x, list) or len(x) != 2:\n        raise Verdict("ERROR", f"{what} must be a list of exactly two endpoints")', '    if not isinstance(x, list) or len(x) < 2:\n        raise Verdict("ERROR", f"{what} must be a list of exactly two endpoints")'),
 ("R2 F3: empty evidence lists allowed", "mv/verifier.py", '    if not isinstance(x, list) or not x:\n        raise Verdict("ERROR", f"{what} must be a non-empty list")', '    if not isinstance(x, list):\n        raise Verdict("ERROR", f"{what} must be a non-empty list")'),
 ("R2: empty batch passes structure", "mv/verifier.py", '        problems.append({"problem": "empty batch"})', '        pass'),
 ("R2: malformed input_hashes accepted", "mv/verifier.py", '        return "ERROR", "malformed input_hashes (name -> 64-hex sha256)", {}, "MALFORMED"', '        status = "MALFORMED"'),
 ("R2 F4: manifest re-read after hashing (TOCTOU)", "m0_provenance.py", '        lines = mbytes.decode("utf-8").splitlines()', '        lines = open(mpath, "rb").read().decode("utf-8").splitlines()'),
 ("R2 F4: replaced input not detected", "m0_provenance.py", '    if (st1.st_dev, st1.st_ino) != (st2.st_dev, st2.st_ino):', '    if False:'),
 ("R2 F4: inputs returned on failure", "m0_provenance.py", '    if rec["status"] != "PASS":\n        inputs = {}', '    if False:\n        inputs = {}'),
 ("R3: manifest name not validated", "m0_provenance.py", '    if (not isinstance(manifest_name, str) or not MANIFEST_NAME_RE.fullmatch(manifest_name)\n            or manifest_name in (".", "..")):', '    if False:'),
 ("R3: manifest read outside containment", "m0_provenance.py", '    st_read, mbytes = _read_inside(mpath, os.path.realpath(bundle_dir), event="manifest_read")', '    st_read, mbytes = "READ", open(mpath, "rb").read()'),
 ("R1 M0: ambiguous anchor accepted", "m0_provenance.py", '    if anchor_digest is not None and anchor_file is not None:  # R1: ambiguous anchor', '    if False:'),
]


def main():
    caught = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, rel, old, new in MUTANTS:
            work = os.path.join(tmp, "w")
            if os.path.exists(work):
                shutil.rmtree(work)
            shutil.copytree(PKG, os.path.join(work, "gen43_trackb"))
            path = os.path.join(work, "gen43_trackb", *rel.split("/"))
            with open(path, "r", encoding="utf-8") as f:
                s = f.read()
            if old not in s:
                print(f"SKIP    {name} (pattern not found)")
                continue
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(s.replace(old, new, 1))
            r = subprocess.run([sys.executable, "-m", "gen43_trackb", "selftest", "--out", os.path.join(tmp, "o")],
                               cwd=work, capture_output=True, text=True)
            hit = r.returncode != 0
            if not hit:  # also run the unit/property tests (some protections are exercised only there)
                u = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", os.path.join("gen43_trackb", "tests"), "-t", "."],
                                   cwd=work, capture_output=True, text=True)
                hit = u.returncode != 0
            caught += hit
            print(f"{'CAUGHT ' if hit else 'MISSED '} {name}")
    print(f"{caught}/{len(MUTANTS)} planted bugs caught")
    return 0 if caught == len(MUTANTS) else 1


if __name__ == "__main__":
    sys.exit(main())

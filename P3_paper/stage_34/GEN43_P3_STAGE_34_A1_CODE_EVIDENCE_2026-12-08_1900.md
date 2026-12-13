# GEN43 Paper 3, Stage 3/4: code evidence for Amendment A1 (frozen runner excerpts), version 2

- **Recorded:** 2026-12-08, about 19:00 CT, by Claude (builder).
- **Version 2** adds what round 2 asked for:
  - the complete G_audit construction (E1);
  - the S2 runner's copies of the same rules (E3);
  - the route N / frozen g, d₀ equivalence result at a non-frozen point (E5);
  - the executed test archive (E6).
- **Source:** every excerpt below is copied verbatim from the frozen repository, P3_phase1/S1_sweep/runner_1.0.0/. Each file's SHA-256 equals its line in P3_phase1/SHA256SUMS.
- **Purpose:** ChatGPT's round-1 review (2026-12-08) accepted A1-1 and A1-2 "subject to code verification". This file supplies that code.

| File | SHA-256 (= SHA256SUMS) |
|---|---|
| gen43_sweep.py | `32a9807ff0e602186202f221eb6f72031f68d3f0ca49266ebc2c63ebd9d61de3` |
| c26/l5.py | `6ca17c56e3e91f7c6de0870dfc4d02a9f348f536b7a4097d8bdf35ea85351617` |
| c26/l5check.py | `21ea4aad7a7a5795376ed8e5ec25aadb65f080263432990d5f73af365958437b` |
| c26/l5gen.py | `e5b5edb2909ebf559784f51bef4a4ef4a223cc9bdd25accfe354048cfbb09756` |

## E1. A1-1: the G_audit schema (c26/l5gen.py)

Where `G1` is set, in `resultant_poly`, lines 67–72:
```python
    audit = {"a_deg_theta_g": a, "b_deg_tau_g": b, "c_deg_theta_Phi": c, "e_deg_tau_Phi": e,
             "G1_Phi_nonzero": not Phi.is_zero, "G1_deg_theta_Phi_ge_1": c >= 1}
    if Phi.is_zero or c < 1:
        audit["G1"] = False
        return sp.Poly(0, TA, domain="QQ"), False, None, audit
    audit["G1"] = True
```
Lines 101 and 103 of the same function:
```python
    audit["extra_point_check"] = ok
    audit["G4_resultant_nonzero"] = not P.is_zero
```
How the 12 entries are built, in `run`, lines 140–164. There are 4 rows; per row, 2 combinations (`comb` = 0, 1, so `combination` = 1, 2), each appended; then 1 gcd entry, appended only if neither resultant is zero:
```python
    G_audit, gfail = [], []
    for j in range(4):
        conds = K.conditions(Bm, j)
        Rs = []
        for comb in range(2):
            lam = [rng.randint(-9, 9) or 1 for _ in conds]
            ...
            P, ok, bound, aud = resultant_poly(g, Phi)
            aud.update({"row": j, "combination": comb + 1, "lambda": lam})
            G_audit.append(aud)
            ...
        if any(R_.is_zero for R_ in Rs):
            continue
        H = sp.gcd(Rs[0], Rs[1])
        G_audit.append({"row": j, "G4_gcd_nonzero": not H.is_zero, "gcd_degree": H.degree()})
```
The code does not enforce the count of 12 itself; the gate does. A1-1 requires exactly one entry per (row, combination) and exactly one gcd entry per row. So a row with a zero resultant, where the code skips its gcd entry, fails the gate. The S2 runner's l5gen.py has the same loop.

The 12-entry schema per record. Run 1 found this schema in all 45 records (gate.json, G4-b by kind):

| Rows | Entry | Required true |
|---|---|---|
| j = 0..3, c = 1 | resultant, combination 1 | G1, G1_Phi_nonzero, G1_deg_theta_Phi_ge_1, G4_resultant_nonzero, extra_point_check |
| j = 0..3, c = 2 | resultant, combination 2 | the same five |
| j = 0..3 | gcd | G4_gcd_nonzero |

## E2. A1-2: `--y2` (gen43_sweep.py)

Line 40:
```python
Y2_K = (0, 15, 20, 35)
```
Lines 335–339, the job command built in `run_job`:
```python
    cmd = [sys.executable, os.path.abspath(__file__), "--job", "--repo", a.repo, "--jobdir", jd, "--w", job["w"],
           "--mu", job["mu"], "--key", job["key"], "--seed", str(seed_of(job))]
    if y2:
        cmd.append("--y2")
```
Lines 569–572, in `stage_grid`, the production grid:
```python
    y2keys = {j["key"] for j in jobs if j["k"] in Y2_K}
    results = {}
    rest = [j for j in jobs if j["key"] not in y2keys]
    results.update(run_many([j for j in jobs if j["key"] in y2keys], a, ch, y2=True))
```

## E3. A1-3: `rational_candidates_without_points` (c26/l5.py, l5check.py, l5gen.py)

Where the list is written, l5.py lines 484–490:
```python
            if not cr:                   # sweep D-S5: no real crossing root with d0 != 0 over this rational tau
                rat_empty.append(e["tau"])
                log(f"    tau = {e['tau']}: no real crossing root with d0 != 0 (nothing to classify)")
    rec["rational_candidates"] = rat
    if rat_empty:
        rec["rational_candidates_without_points"] = rat_empty
```
How the independent checker accepts it, l5check.py lines 213–220:
```python
                    # sweep D-S5: accepted only if g(theta, t0) has no real root with d0 != 0 (re-checked here)
                    gt = sp.Poly(g.as_expr().subs(TA, t0), TH, domain="QQ")
                    d0t = sp.Poly(d0.as_expr().subs(TA, t0), TH, domain="QQ")
                    rest = sp.quo(gt, sp.gcd(gt, d0t ** 4)) if not d0t.is_zero else gt
                    no_pts = (str(t0) in set(l5.get("rational_candidates_without_points", []))
                              and sp.Poly(rest, TH).count_roots() == 0)
```
How the generation check counts it as part of the rational set, l5gen.py line 135:
```python
    rational = sorted({c["tau"] for c in l5["rational_candidates"]} | set(l5.get("rational_candidates_without_points", [])))
```

The S2 runner (S2_mass_and_b2/runner_1.0.0, l5check.py SHA-256 `0f198101294f50c054b19230d30673e7022100d785f25a99b07834f64e36e401`, l5gen.py `ae259ee0b2fe0d6c6cb311a1814197a62df2d384997584d1c316ca120731a297`) has the same rule: l5check.py lines 225–227 and l5gen.py line 143.

So the frozen pipeline already treats the union as the rational set, and requires no real root with d₀ ≠ 0 over each τ in the second list. A1-3 v3 uses **this rule exactly**, `rest = g / gcd(g, d₀⁴)` (or g if d₀ ≡ 0) with zero real roots. It applies the rule to route N's g and d₀, after an exact check that they are constant multiples of the frozen pipeline's own g and d₀ (E5).

## E4. A1-4: exact roots (records)

Witness l5.json, `rational_candidates`, at τ = 1/10 and τ = −1/10:
`"p": ["0", "1"]` (that is, p = θ), `"interval": ["0", "0"]`, `"m_Q": 2`, `"type": "2J2+2J1"`.

## E5. Route N's g, d₀ against the frozen pipeline's (non-frozen point b₂ = 2/5)

- **Frozen side.** The frozen pipeline's g and d₀ are written to l5_evidence.json as `g` and `d0` (dicts "i,j" → coefficient of θ^i τ^j). Its own checker requires that they equal the rebuilt ones (l5check.py, check "(1) g (B20, rebuilt) equals evidence g").
- **Comparison.** At the non-frozen S2 point b₂ = 2/5, m² = 823/142944, route N's g(θ, τ) and d₀(θ, τ) (Stage 0 code) were compared as bivariate polynomials, exactly, with the frozen runner's freshly regenerated l5_evidence.json.
  - g_N = 1 · g_frozen;
  - d₀_N = 1 · d₀_frozen.
- **Run 2.** This comparison runs at every one of the 45 points, before any G4-d check uses g or d₀.

## E6. The executed A1 tests (archive a1_tests.json)

Run on 2026-12-08 at the non-frozen job b₂ = 2/5 and on synthetic polynomials, with code 1.1.0.

**Result: 22/22 MATCH.** `a1_tests.json` SHA-256: `1f4881429aed2a582209bd5a46c0fef54f18f4909a0756768f4586b4370b4520`.

| Test | Construction | Expected | Observed | Verdict |
|---|---|---|---|---|
| T-A1-0 | G4-d on the unmodified non-frozen record (with E5 equivalence) | PASS | PASS | MATCH |
| T-A1-1a | unmodified gen_audit | PASS | PASS | MATCH |
| T-A1-1b | combination entry, extra_point_check = false | FAIL | FAIL | MATCH |
| T-A1-1c | gcd entry, G4_gcd_nonzero = false | FAIL | FAIL | MATCH |
| T-A1-1d | one entry removed | FAIL | FAIL | MATCH |
| T-A1-2a | fresh re-run vs record | PASS | PASS | MATCH |
| T-A1-2b | record with an extra field (Y2) | FAIL | FAIL | MATCH |
| T-A1-3 | τ = 0 (real crossing roots, d₀ ≠ 0) moved to the without-points list | FAIL (rule: rest has 4 real roots) | FAIL | MATCH |
| T-A1-4a | degenerate interval with p(x) ≠ 0 | FAIL | FAIL | MATCH |
| T-A1-4b | degenerate interval with quadratic p | FAIL | FAIL | MATCH |
| T-A1-5a | τ in both lists | FAIL | FAIL | MATCH |
| T-A1-5b | duplicate τ in the without-points list | FAIL | FAIL | MATCH |
| T-A1-6a | factor product, all factors | equal | equal | MATCH |
| T-A1-6b | factor product, one factor left out | not equal | not equal | MATCH |
| T-A1-6c | factor_table product check | true | true | MATCH |
| T-A1-7a | **multiplicity edge**: g = p⁵(θ² + 1), d₀ = p, p = θ − ½ (p divides d₀, but 5 > 4·1) | reject | reject | MATCH |
| T-A1-7b | g = p⁴(θ² + 1), d₀ = p | accept | accept | MATCH |
| T-A1-7c | g = p(θ² + 1), d₀ = p (a genuine without-points case) | accept | accept | MATCH |
| T-A1-8a | **d₀ ≡ 0**, g with a real root (rest = g) | reject | reject | MATCH |
| T-A1-8b | d₀ ≡ 0, g = θ² + 1 | accept | accept | MATCH |
| T-A1-8c | g ≡ 0 | reject | reject | MATCH |
| T-A1-9 | frozen evidence g with one coefficient changed | FAIL (equivalence) | FAIL | MATCH |

Each failing test was confirmed to fail for its intended reason. The per-test G4-d records are archived with a1_tests.json.

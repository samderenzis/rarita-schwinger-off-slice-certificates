# GEN43 Paper 3, Stage 3/4: code evidence for Amendment A1 (frozen runner excerpts)

- **Recorded:** 2026-12-08, about 18:30 CT, by Claude (builder).
- **Source:** every excerpt below is copied verbatim from the frozen repository, P3_phase1/S1_sweep/runner_1.0.0/. Each file's SHA-256 equals its line in P3_phase1/SHA256SUMS.
- **Purpose:** ChatGPT's round-1 review (2026-12-08) accepted A1-1 and A1-2 "subject to code verification". This file supplies that code.

| File | SHA-256 (= SHA256SUMS) |
|---|---|
| gen43_sweep.py | `32a9807ff0e602186202f221eb6f72031f68d3f0ca49266ebc2c63ebd9d61de3` |
| c26/l5.py | `6ca17c56e3e91f7c6de0870dfc4d02a9f348f536b7a4097d8bdf35ea85351617` |
| c26/l5check.py | `21ea4aad7a7a5795376ed8e5ec25aadb65f080263432990d5f73af365958437b` |
| c26/l5gen.py | `e5b5edb2909ebf559784f51bef4a4ef4a223cc9bdd25accfe354048cfbb09756` |

## E1. A1-1: the G_audit schema (c26/l5gen.py)

Each resultant entry. These lines are the audit dict built in `resultant_poly`, lines 66–68, 101 and 103:
```python
    audit = {"a_deg_theta_g": a, "b_deg_tau_g": b, "c_deg_theta_Phi": c, "e_deg_tau_Phi": e,
             "G1_Phi_nonzero": not Phi.is_zero, "G1_deg_theta_Phi_ge_1": c >= 1}
    ...
    audit["extra_point_check"] = ok
    ...
    audit["G4_resultant_nonzero"] = not P.is_zero
```
The gcd entry, one per row, at line 164:
```python
        G_audit.append({"row": j, "G4_gcd_nonzero": not H.is_zero, "gcd_degree": H.degree()})
```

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

So the frozen pipeline already treats the union as the rational set, and requires no real root with d₀ ≠ 0 over each τ in the second list. A1-3 re-checks the same property independently, with route N's g (Stage 0 code), not the E1 g used by the frozen pipeline.

## E4. A1-4: exact roots (records)

Witness l5.json, `rational_candidates`, at τ = 1/10 and τ = −1/10:
`"p": ["0", "1"]` (that is, p = θ), `"interval": ["0", "0"]`, `"m_Q": 2`, `"type": "2J2+2J1"`.

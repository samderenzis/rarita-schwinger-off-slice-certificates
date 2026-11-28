# Erratum: the paper's witness covector (2026-11-27 21:30)

**Scope:** documentation only. No code, certificate, verdict, test or reference output is affected. The files concerned are kept unedited, as for every earlier erratum; this note supersedes them where they conflict.

## The error

Two Stage B documents give the paper's witness covector the wrong way round:

| File | Place | Written | Correct |
|---|---|---|---|
| `GEN43_STAGE_B_B6_REPORT_2026-11-27_0200.md` | identification table, row "Witness covector" (line 232) | ξ* = (99/20, 0, 1, 0), "the ray ξ′ at τ = 9/11 (2τ/(1 − τ²) = 99/20)" | ξ* = (20/99, 0, 1, 0), the ray ξ′ at **τ = 1/10** (2τ/(1 − τ²) = 20/99) |
| `GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md` | §1, row "Covector" (line 15) | k* (ξ* = (99/20, 0, 1, 0), τ = 9/11) | k* (ξ* = (20/99, 0, 1, 0), **τ = 1/10**) |

## Why the correct value is (20/99, 0, 1, 0)

- The paper: `paper/main.tex` of [rarita-schwinger-well-posedness](https://github.com/samderenzis/rarita-schwinger-well-posedness) gives ξ* = E(y₀)ᵀk* = (20/99, 0, 1, 0), and its `data/witness.txt` gives `xi* = (20/99, 0, 1, 0)  r = 101/99`.
- Consistency: |(20/99, 0, 1, 0)| = 101/99 = r, as both documents state. The wrong vector has norm 101/20, so the written row did not even agree with its own r.
- Stage B uses ξ′(τ) = (2τ, 0, 1 − τ², 0) (B3 report, R4). At τ = 1/10 this is (1/5, 0, 99/100, 0) = (99/100)·(20/99, 0, 1, 0), with |ξ′| = 1 + τ² = 101/100.

## What used the correct value all along

- `gen43_trackb/mv/g5_claims.py` (slice crossing at s* = 20/99 ↔ τ = 1/10).
- `B6_audit_q_free/check_5q.py` and `check_5q_b36.py` (k = E(y₀)^(−T)ξ* = (20/99, 0, 3, 0)).
- The slice-crossing certificates B16 and B22 (τ = 1/10, ε = 0), and the crossing-curve tool, which reproduces the on-slice witness at τ = 1/10.

No Python file in this repository contains 99/20 or 9/11. Elsewhere, 99/20 appears only as an unrelated ε bound (99/20 = 4.95) in two B40 certificate names, and other matches in JSON files are parts of longer numbers.

## How it was found

The error was found in the GitHub alignment audit of 2026-11-27, by comparing the Stage B documents with the paper repository. AI work; not human-verified.

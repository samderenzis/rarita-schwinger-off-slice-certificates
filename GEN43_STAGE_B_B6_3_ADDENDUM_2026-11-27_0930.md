# GEN43 Track B — Stage B, revision B6.3 (automated mutation scan and blind-spot tests)

> **WORK-IN-PROGRESS (B6.3, 2026-11-27 09:45 CT).** Every check passes on the build machine; the owner's full Windows re-run is pending.

- **Written:** 2026-11-27, by Claude. **Not human-verified.** AI agreement is not human review. Passing tests is not mathematical correctness.
- **Owner instruction (2026-11-27 08:18 CT, verbatim):** *"Reanalyze seek more tests"*.
- **Scope:**
  - New tests and a new analysis tool only.
  - **The verifier code is unchanged from B6.2** (`gen43-mv/0.7.2-B6.2`); only the package version moved to `0.7.3-stageB-B6.3`.
  - No certificate, control or verdict changed. Nothing was committed or pushed.

## 1. New tool: `tools/mutation_scan.py` (automated mutation testing)

- **What it does:**
  - Generates small automatic changes in the exact-arithmetic core (`mv/` modules interval, boxcheck, poly, aeval, mpoly, linalg, qsqrt, numth), one at a time: comparison flips (`<` ↔ `<=`, `>` ↔ `>=`, `==` ↔ `!=`), `+` ↔ `−`, `*` → `+`, `and` ↔ `or`, `not` removed, `min` ↔ `max`, the constants 0 ↔ 1, and `True` ↔ `False`. That is 556 mutants in all.
  - Runs a fast detector on each: the Stage A self-test plus the unit tests of Stage A, B1, B6.2 and B6.3.
- **Verdicts:** a mutant is KILLED if any check fails, and SURVIVED otherwise.
- **How survivors are handled:** each survivor is inspected. It is either a **blind spot**, where a test is missing, or an **equivalent mutant**, where the change cannot alter behaviour.
- **Design:** the same as the planted-bug runner (frozen snapshot, baseline first, parallel, JSON/CSV with a hash, `--ids` to re-run selected mutants).
- **Relation to the planted bugs:** the planted bugs (144) are hand-written defects in the *checks*. This scan sweeps the *arithmetic* mechanically.

## 2. Results on a deterministic sample (20 mutants per module, 160 in total), build machine

| Round | Detector | Killed | Survived |
|---|---|---|---|
| 1 | B6.2 tests | 119 / 160 (74.4 %) | 41 |
| 2 | + first B6.3 tests | 13 / 41 | 28 |
| 3 | + survivor-targeted tests | 14 / 28 | 14 |
| 4 | + two final tests (`lc`, `sign(1, 0, d)`) | 2 / 2 | 12 |
| **Total** | | **148 / 160** | **12, all shown equivalent** |

**The 12 equivalent survivors.** For each, the reason no test can kill it:

| Mutant | Why it is equivalent |
|---|---|
| interval-023 (`lo >= 0` → `lo > 0` in `__pow__`) | For lo = 0 both branches return [0, hiⁿ] |
| boxcheck-083 | Changes only a key inside the `details` of a NOT PROVEN result, never a verdict |
| poly-016 (`or` → `and` for empty inputs of `mul`) | Both paths return the zero polynomial |
| poly-059 (`squarefree_part` for linear p) | Both paths return monic(p) |
| poly-061 (`is_squarefree` for constants) | Both paths return True |
| aeval-013 (`_theta_is_root_of` with a constant g) | Unreachable: `is_zero` returns before calling it when deg(g) = 0 |
| aeval-038, aeval-049 (`MAX_BISECT` off by one) | The limit (20,000 bisections) is never reached |
| aeval-066 (`<= 0` → `< 0` in `check_generator`) | Sign 0 would mean h(θ) is an endpoint; earlier checks already reject an endpoint root |
| qsqrt-019, qsqrt-022, qsqrt-024 (sign of a zero part off by one) | The final test on a² − b²d restores the correct sign in every case |

Every non-equivalent mutant in the sample is now killed. The other 396 mutants were not run here; see §4.

## 3. New test file: `tests/test_stage_b63_core.py` (34 tests, about 40 s)

- **Exact-arithmetic corners:**
  - Interval equality, and powers of signed intervals.
  - **The rational-θ path of AEVAL.** A defining polynomial with a rational root, where bisection lands on θ exactly. These lines were never run by any certificate.
  - Linear and degree-0 defining polynomials.
  - Containment FAILED and NOT PROVEN branches, and tiling rejections.
- **Number theory against brute force:**
  - **Miller–Rabin against trial division** for 400 random n up to 10⁹, Carmichael numbers, strong pseudoprimes (2047, 3215031751, …) and large known primes.
  - Divisors, rational squares.
  - Size limits give INCONCLUSIVE, never a wrong answer.
- **Survivor-targeted tests:**
  - Interval matrix products, and strict interior subsets.
  - `lc`, `degrees`, MPoly equality and exponent validation, `from_json` limits, √d enclosures of perfect squares, `rank_aeval` of empty matrices.
  - The default `max_depth`, and the rejection branches of `check_generator`.
- **M0 provenance failure paths, never tested before** (security-relevant):
  - a listed file missing;
  - an unreadable file;
  - a file deleted during reading;
  - a file swapped for a link outside the bundle after reading (skipped on Windows);
  - an empty trust-anchor file;
  - paths on different drives;
  - blank manifest lines.
- **Metamorphic tests on the real G-5 certificates:**
  - Random sub-boxes of certified B40 boxes must certify. If a property is proven on a box, it holds on every sub-box.
  - Key order and whitespace must not change the canonical hash or the verdict.
- **An independent re-check of B40 without Bernstein:**
  - At 444 exact random rational points (3 in each of the 148 boxes) inside the certified boxes, the certified Q̂ = a₂y² + a₁y + a₀ is evaluated exactly.
  - It must have a₂ > 0, a₁ < 0, a₀ ≥ 0 and a₁² − 4a₂a₀ ≥ 0, so that all characteristic roots are real.
  - All points pass.
- **Exhaustive field fuzzing:**
  - Every object field of one certificate per claim type is set, one at a time, to None, "x" or [].
  - The verifier must never raise, and may certify only if the certificate also certifies with that field deleted (i.e. the field is optional).
  - No violation was found.

## 4. Checks on the build machine (Linux, Python 3.13)

| Run | Result |
|---|---|
| `stageb --regenerate` | 328 CERTIFIED, 98/98 controls, regeneration MATCH, digest `61088fe886a8a656cede4498f598440d4ba56536cc93fc10db69b89cb251766f` |
| `unittest` | **145 tests OK** (111 + 34) |
| `selftest` | ALL PASS, digest `802a540c7e995e773ca84efa6d8cd7ecc0a07ed5a61f5ee7d8ca684274062782` |
| Planted-bug runner | unchanged list of 144 (expected 144/144) |

**Recommended on the owner's PC: the full 556-mutant scan,** `python tools\mutation_scan.py --workers 10` (about 20–30 minutes). Its survivors should be only the equivalent kinds listed above. Any other survivor is a new blind spot to fix.

## 5. Owner's runs of B6.3

- Planted-bug runner (144): PENDING: the owner's B6.3 runs had not been received when this snapshot was made
- Short form: PENDING: the owner's B6.3 runs had not been received when this snapshot was made
- Full mutation scan (556): PENDING: the owner's B6.3 runs had not been received when this snapshot was made

## 6. Limits

- Mutation testing measures whether tests *notice* changes. It cannot show the code is correct.
- Equivalence was argued by inspection (Claude), not proven formally.
- The scan covers 8 core modules, not the claim handlers. Those are covered by the 98 negative controls and the 144 planted bugs.
